from flask import Flask, request, render_template, jsonify, g, flash, redirect, url_for
import subprocess
import os
import uuid
import shutil
import json
import secrets
import time
from functools import wraps

# 注意：这些是相对导入，请确保 app.py 位于 pro 文件夹内
from .models import db, User, Submission
from .auth import auth_bp
from .security import verify_token
from .judger import judge_submission
from .admin import admin_bp
from .pk import pk_bp
from werkzeug.utils import secure_filename

def create_app(instance_path):
    

    instance_path = os.path.abspath(instance_path)
    
    app = Flask(
        __name__,
        instance_path=instance_path,
        instance_relative_config=True,
        template_folder='templates',
        static_folder='web',
        static_url_path='/static'
    )

    # --- 关键配置：锁定头像文件夹的绝对路径 ---
    # 使用 app.root_path (项目根目录) 拼接，确保万无一失
    # 路径：/home/point/pro/web/avatars
    AVATARS_DIR = os.path.abspath(os.path.join(app.root_path, 'web', 'avatars'))
    os.makedirs(AVATARS_DIR, exist_ok=True)
    app.config['AVATARS_DIR'] = AVATARS_DIR

    MUSIC_DIR = os.path.abspath(os.path.join(app.root_path, 'web', 'music'))
    os.makedirs(MUSIC_DIR, exist_ok=True)
    app.config['MUSIC_DIR'] = MUSIC_DIR

    # --- 关键配置：锁定数据库的绝对路径 ---
    # 路径：/home/point/pro/instance/app.db
    db_path = os.path.join(instance_path, 'app.db')
    app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{db_path}"
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    # 启动时打印确认
    print(f"[*] 服务器正在读取数据库: {db_path}")


    # 【调试用】启动时打印出这两个核心路径，你在终端一眼就能看到程序在读哪里的数据
    print(f"[*] 数据库绝对路径: {db_path}")
    print(f"[*] 头像保存绝对路径: {AVATARS_DIR}")

    app.config['SECRET_KEY'] = secrets.token_hex(16)




    db.init_app(app)
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(admin_bp)
    app.register_blueprint(pk_bp)




    def allowed_avatar(filename):
        ext = filename.rsplit('.', 1)[-1].lower() if '.' in filename else ''
        return ext in {'png', 'jpg', 'jpeg', 'gif', 'webp'}

    def allowed_music(filename):
        ext = filename.rsplit('.', 1)[-1].lower() if '.' in filename else ''
        return ext in {'mp3', 'wav', 'ogg', 'm4a'}

    def normalize_track_title(filename):
        base = os.path.splitext(filename)[0]
        return base.replace('_', ' ').replace('-', ' ').strip() or filename



    def load_problems():
        problems = []
        problems_dir = os.path.join(os.path.dirname(__file__), 'problems')
        if os.path.exists(problems_dir):
            for pid in sorted(os.listdir(problems_dir)):
                config_path = os.path.join(problems_dir, pid, 'config.json')
                if os.path.exists(config_path):
                    try:
                        with open(config_path, 'r', encoding='utf-8') as f:
                            cfg = json.load(f)
                            problems.append({
                                'pid': pid,
                                'title': cfg.get('title', '未命名'),
                                'difficulty': cfg.get('difficulty', '简单')
                            })
                    except Exception:
                        continue
        return problems

    @app.before_request
    def load_logged_in_user():
        token = request.cookies.get('session_token')
        g.user = None
        if token:
            user_data = verify_token(token)
            if user_data and user_data.get('user_id'):
                g.user = User.query.get(user_data['user_id'])

    def login_required(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if g.user is None:
                flash('此页面需要登录后访问。', 'error')
                return redirect(url_for('auth.login', next=request.url))
            return f(*args, **kwargs)
        return decorated_function

    @app.route('/')
    def home():
        problems = load_problems()
        return render_template('index.html', problems=problems, current_user=g.user)

    @app.route('/api/music/tracks')
    def list_music_tracks():
        tracks = []
        try:
            for name in sorted(os.listdir(app.config['MUSIC_DIR'])):
                full_path = os.path.join(app.config['MUSIC_DIR'], name)
                if os.path.isfile(full_path) and allowed_music(name):
                    tracks.append({
                        'filename': name,
                        'title': normalize_track_title(name),
                        'url': f"/static/music/{name}",
                    })
        except Exception:
            tracks = []
        return jsonify({'success': True, 'tracks': tracks})

    @app.route('/problem/<pid>')
    @login_required
    def workspace(pid):
        return render_template('workspace.html', pid=pid, current_user=g.user)

    @app.route('/profile', methods=['GET', 'POST'])
    @login_required
    def profile():
        if request.method == 'POST':
            nickname = (request.form.get('nickname') or '').strip()
            if len(nickname) > 80:
                flash('昵称长度不能超过 80 个字符。', 'error')
                return redirect(url_for('profile'))
            g.user.nickname = nickname or None
            db.session.commit()
            flash('个人资料已更新。', 'success')
            return redirect(url_for('profile'))
        return render_template('profile.html', current_user=g.user)





    # --- 关键修复 3: 上传头像接口 (解决持久化和路径问题) ---
    @app.route('/api/profile/avatar', methods=['POST'])
    @login_required
    def upload_avatar():
        avatar = request.files.get('avatar')
        if not avatar or not avatar.filename:
            return jsonify({'success': False, 'error': '未选择头像文件'}), 400

        if not allowed_avatar(avatar.filename):
            return jsonify({'success': False, 'error': '仅支持 png/jpg/jpeg/gif/webp 格式'}), 400

        # 文件大小再次校验 (5MB)
        avatar.seek(0, os.SEEK_END)
        if avatar.tell() > 5 * 1024 * 1024:
            return jsonify({'success': False, 'error': '文件不能超过 5MB'}), 400
        avatar.seek(0)

        # # 生成唯一文件名
        # ext = avatar.filename.rsplit('.', 1)[-1].lower()
        # new_name = f"{g.user.id}_{uuid.uuid4().hex[:8]}.{ext}"
        # save_path = os.path.join(app.config['AVATARS_DIR'], new_name)
        ext = avatar.filename.rsplit('.', 1)[-1].lower()
        
        # 统一使用 g.user.id + 8位随机码
        new_name = f"{g.user.id}_{uuid.uuid4().hex[:8]}.{ext}"
        save_path = os.path.join(app.config['AVATARS_DIR'], new_name)
        
        try:
            avatar.save(save_path)
            
            # 重新赋值
            new_url = f"/static/avatars/{new_name}"
            
            # 重新查询获取最新user并更新（避免session中的g.user离线导致缓存问题）
            current_db_user = User.query.get(g.user.id)
            current_db_user.avatar_url = new_url
            db.session.commit()
            
            # 同步更新当前请求的g.user
            g.user.avatar_url = new_url
            
            print(f"DEBUG: 数据库已保存 URL: {g.user.avatar_url}")
            
            # print(f"DEBUG: 成功保存到数据库，路径为: {g.user.avatar_url}")
            return jsonify({'success': True, 'avatar_url': g.user.avatar_url})
        except Exception as e:
            db.session.rollback()
            return jsonify({'success': False, 'error': str(e)}), 500
        
    @app.route('/api/profile/avatar/reset', methods=['POST'])
    @login_required
    def reset_avatar():
        old_url = (g.user.avatar_url or '').strip()
        g.user.avatar_url = None
        db.session.commit()

        if old_url.startswith('/static/avatars/'):
            try:
                old_filename = old_url.replace('/static/avatars/', '').split('?', 1)[0]
                old_path = os.path.join(app.config['AVATARS_DIR'], old_filename)
                if os.path.exists(old_path):
                    os.remove(old_path)
            except Exception:
                pass
        return jsonify({'success': True})















    @app.route('/api/problem/<pid>')
    @login_required
    def api_get_problem(pid):
        prob_dir = os.path.join(os.path.dirname(__file__), 'problems', pid)
        if not os.path.exists(prob_dir):
            return jsonify({'success': False, 'error': '题目不存在'})
        try:
            with open(os.path.join(prob_dir, 'config.json'), 'r', encoding='utf-8') as f:
                config = json.load(f)
            with open(os.path.join(prob_dir, 'problem.md'), 'r', encoding='utf-8') as f:
                markdown = f.read()
            return jsonify({
                'success': True,
                'pid': pid,
                'title': config.get('title', '未命名'),
                'time_limit': config.get('time_limit', 1000),
                'memory_limit': config.get('memory_limit', 128),
                'markdown': markdown
            })
        except Exception as e:
            return jsonify({'success': False, 'error': str(e)})

    @app.route('/run', methods=['POST'])
    @login_required
    def run_local():
        data = request.json
        lang = data['lang']
        code = data['code']
        stdin = data.get('input', '')
        uid = str(uuid.uuid4())[:8]
        path = os.path.join(app.instance_path, f'run_{uid}')
        os.makedirs(path, exist_ok=True)
        try:
            if lang == 'cpp':
                src = os.path.join(path, 'm.cpp')
                exe_name = 'x.exe' if os.name == 'nt' else 'x'
                exe_path = os.path.join(path, exe_name)
                with open(src, 'w', encoding='utf-8') as f: f.write(code)
                c = subprocess.run(['g++', src, '-std=c++17', '-O2', '-o', exe_path], capture_output=True, text=True, timeout=10)
                if c.returncode != 0: return jsonify({'output': 'Compile Error:\n' + c.stderr})
                r = subprocess.run([exe_path], input=stdin, capture_output=True, text=True, timeout=5)
                return jsonify({'output': r.stdout + r.stderr})
            if lang == 'python':
                python_executable = shutil.which('python') or shutil.which('python3')
                r = subprocess.run([python_executable, '-c', code], input=stdin, capture_output=True, text=True, timeout=5)
                return jsonify({'output': r.stdout + r.stderr})
            if lang == 'java':
                src = os.path.join(path, 'Main.java')
                with open(src, 'w', encoding='utf-8') as f: f.write(code)
                c = subprocess.run(['javac', '-d', path, src], capture_output=True, text=True, timeout=10)
                if c.returncode != 0: return jsonify({'output': 'Compile Error:\n' + c.stderr})
                r = subprocess.run(['java', '-cp', path, 'Main'], input=stdin, capture_output=True, text=True, timeout=5)
                return jsonify({'output': r.stdout + r.stderr})
            return jsonify({'output': 'Unsupported language'})
        except subprocess.TimeoutExpired:
            return jsonify({'output': 'Time Limit Exceeded (5s)'})
        except Exception as e:
            return jsonify({'output': str(e)})
        finally:
            shutil.rmtree(path, ignore_errors=True)

    @app.route('/api/submit', methods=['POST'])
    @login_required
    def submit_oj():
        data = request.json
        result = judge_submission(data['pid'], data['lang'], data['code'], user_id=g.user.id)
        
        # 记录用户的提交行为
        sub = Submission(user_id=g.user.id, pid=data['pid'], lang=data['lang'], code=data['code'], status=result.get('status', 'Unknown'))
        db.session.add(sub)
        db.session.commit()
        
        return jsonify(result)

    return app