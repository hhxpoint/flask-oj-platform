from flask import Blueprint, render_template, jsonify, request, flash, redirect, url_for
from functools import wraps
from flask import g
from .models import db, User
import psutil
import platform
import time

BOOT_TIME = time.time()

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

def admin_required(f):
    """管理员保护装饰器"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not g.user or g.user.role != 'admin':
            flash("您没有权限访问此页面。", "error")
            return redirect(url_for('home'))
        return f(*args, **kwargs)
    return decorated_function

@admin_bp.route('/')
@admin_required
def index():
    """管理员仪表盘"""
    return render_template('admin/dashboard.html')

@admin_bp.route('/users')
@admin_required
def users():
    """用户管理页面"""
    page = request.args.get('page', 1, type=int)
    users_pagination = User.query.order_by(User.created_at.desc()).paginate(page=page, per_page=15)
    return render_template('admin/users.html', users_pagination=users_pagination)

@admin_bp.route('/api/users/<user_id>/role', methods=['POST'])
@admin_required
def update_user_role(user_id):
    """更新用户角色"""
    user = User.query.get(user_id)
    if not user:
        return jsonify({"success": False, "error": "用户不存在"}), 404
    
    new_role = request.json.get('role')
    if new_role not in ['user', 'admin']:
        return jsonify({"success": False, "error": "无效的角色"}), 400
        
    user.role = new_role
    db.session.commit()
    
    flash(f"用户 {user.username} 的角色已更新为 {new_role}。", "success")
    return jsonify({"success": True})

@admin_bp.route('/api/stats')
@admin_required
def api_stats():
    """获取系统统计信息"""
    cpu_percent = psutil.cpu_percent(interval=1)
    mem = psutil.virtual_memory()
    disk = psutil.disk_usage('/')
    
    total_users = User.query.count()
    admin_users = User.query.filter_by(role='admin').count()
    
    uptime = int(time.time() - BOOT_TIME)
    
    return jsonify({
        "cpu": cpu_percent,
        "raw_cpu": cpu_percent,
        "mem": mem.percent,
        "mem_used": f"{mem.used / (1024**3):.2f} GB",
        "mem_total": f"{mem.total / (1024**3):.2f} GB",
        "disk": disk.percent,
        "disk_used": f"{disk.used / (1024**3):.2f} GB",
        "disk_total": f"{disk.total / (1024**3):.2f} GB",
        "uptime": uptime,
        "os": f"{platform.system()} {platform.release()}",
        "total_users": total_users,
        "admin_users": admin_users
    })

@admin_bp.route('/api/users/<user_id>', methods=['GET'])
@admin_required
def get_user_info(user_id):
    """获取用户详情"""
    user = User.query.get(user_id)
    if not user:
        return jsonify({"success": False, "error": "用户不存在"}), 404
        
    return jsonify({
        "success": True,
        "user": {
            "id": user.id,
            "username": user.username,
            "nickname": user.nickname or '',
            "display_name": user.display_name,
            "role": user.role,
            "avatar_url": user.get_avatar,
            "created_at": user.created_at.strftime('%Y-%m-%d %H:%M:%S')
        }
    })

@admin_bp.route('/api/users/<user_id>', methods=['PUT'])
@admin_required
def update_user_info(user_id):
    """更新用户信息"""
    user = User.query.get(user_id)
    if not user:
        return jsonify({"success": False, "error": "用户不存在"}), 404
        
    data = request.json
    if 'nickname' in data:
        user.nickname = data['nickname']
    if 'role' in data and data['role'] in ['user', 'admin']:
        user.role = data['role']
        
    if 'avatar_b64' in data and data['avatar_b64']:
        try:
            import base64
            import time
            import os
            from flask import current_app
            
            b64_data = data['avatar_b64']
            if ',' in b64_data:
                b64_data = b64_data.split(',')[1]
                
            image_data = base64.b64decode(b64_data)
            
            avatars_dir = current_app.config.get('AVATARS_DIR') or os.path.join(current_app.root_path, 'web', 'avatars')
            os.makedirs(avatars_dir, exist_ok=True)
            
            filename = f"avatar_{user_id}_{int(time.time())}.png"
            file_path = os.path.join(avatars_dir, filename)
            
            with open(file_path, 'wb') as f:
                f.write(image_data)
                
            user.avatar_url = f"/static/avatars/{filename}"
            
        except Exception as e:
            return jsonify({"success": False, "error": f"头像解析失败: {str(e)}"}), 500
            
    elif 'avatar_url' in data:
        user.avatar_url = data['avatar_url']
        
    db.session.commit()
    flash(f"用户 {user.username} 的信息已更新。", "success")
    return jsonify({"success": True})

@admin_bp.route('/api/users/<user_id>', methods=['DELETE'])
@admin_required
def delete_user(user_id):
    """删除用户"""
    if g.user.id == user_id:
        return jsonify({"success": False, "error": "不能删除当前登录的管理员本身"}), 403
        
    user = User.query.get(user_id)
    if not user:
        return jsonify({"success": False, "error": "用户不存在"}), 404
        
    username = user.username
    db.session.delete(user)
    db.session.commit()
    flash(f"用户 {username} 已被永久删除。", "success")
    return jsonify({"success": True})

@admin_bp.route('/api/users/<user_id>/submissions', methods=['GET'])
@admin_required
def get_user_submissions(user_id):
    from .models import Submission
    user = User.query.get(user_id)
    if not user:
        return jsonify({"success": False, "error": "用户不存在"}), 404
        
    subs = Submission.query.filter_by(user_id=user_id).order_by(Submission.created_at.desc()).limit(50).all()
    sub_data = []
    for s in subs:
        sub_data.append({
            'id': s.id,
            'pid': s.pid,
            'lang': s.lang,
            'status': s.status,
            'created_at': s.created_at.strftime('%Y-%m-%d %H:%M:%S')
        })
    return jsonify({"success": True, "submissions": sub_data})
