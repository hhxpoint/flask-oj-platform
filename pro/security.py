from werkzeug.security import generate_password_hash, check_password_hash
from itsdangerous import URLSafeTimedSerializer as Serializer
from flask import current_app

def generate_token(user_id, username, role):
    """生成用于 cookie 的安全令牌"""
    s = Serializer(current_app.config['SECRET_KEY'])
    return s.dumps({'user_id': user_id, 'username': username, 'role': role})

def verify_token(token):
    """验证令牌并返回用户信息"""
    s = Serializer(current_app.config['SECRET_KEY'])
    try:
        # 令牌有效期设置为 1 天
        data = s.loads(token, max_age=86400) 
    except:
        return None
    return data

def hash_password(password):
    """将密码哈希化"""
    return generate_password_hash(password)

def check_hashed_password(hashed_password, password):
    """校验哈希密码"""
    return check_password_hash(hashed_password, password)
