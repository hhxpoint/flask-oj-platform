from flask import Blueprint, request, render_template, jsonify, redirect, url_for, make_response, flash
from pro.models import db, User
from pro.security import hash_password, check_hashed_password, generate_token

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        if not username or not password:
            flash('请输入用户名和密码', 'error')
            return redirect(url_for('auth.login'))

        user = User.query.filter_by(username=username).first()

        if user and check_hashed_password(user.password_hash, password):
            # 登录成功，生成 token 并写入 cookie
            token = generate_token(user.id, user.username, user.role)
            response = make_response(redirect(url_for('home')))
            # 设置 cookie，HttpOnly=True 防止客户端脚本访问
            response.set_cookie('session_token', token, httponly=True, samesite='Lax')
            flash('登录成功！', 'success')
            return response
        else:
            flash('用户名或密码错误', 'error')
            return redirect(url_for('auth.login'))
            
    page_html = render_template('login.html')
    return render_template('index.html', current_user=None, problems=[], page_html=page_html)

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')

        if not username or not password or not confirm_password:
            flash('所有字段均为必填项', 'error')
            return redirect(url_for('auth.register'))
        
        if password != confirm_password:
            flash('两次输入的密码不一致', 'error')
            return redirect(url_for('auth.register'))

        if User.query.filter_by(username=username).first():
            flash('用户名已存在', 'error')
            return redirect(url_for('auth.register'))

        # 创建新用户
        new_user = User(
            username=username,
            password_hash=hash_password(password)
        )

        # 自动将第一个注册的用户设置为管理员
        if User.query.count() == 0:
            new_user.role = 'admin'
            flash('恭喜！作为第一个用户，您已自动成为管理员。', 'success')

        db.session.add(new_user)
        db.session.commit()

        flash('注册成功，请登录！', 'success')
        return redirect(url_for('auth.login'))

    page_html = render_template('register.html')
    return render_template('index.html', current_user=None, problems=[], page_html=page_html)

@auth_bp.route('/logout')
def logout():
    # 登出，清除 cookie
    response = make_response(redirect(url_for('home')))
    response.delete_cookie('session_token')
    flash('您已成功退出登录。', 'info')
    return response
