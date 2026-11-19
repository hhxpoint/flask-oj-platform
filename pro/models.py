from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os
import uuid
from urllib.parse import quote
from sqlalchemy import UniqueConstraint

db = SQLAlchemy()

def generate_uuid():
    return str(uuid.uuid4())

class User(db.Model):
    """用户模型"""
    id = db.Column(db.String(36), primary_key=True, default=generate_uuid)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    role = db.Column(db.String(20), nullable=False, default='user') # 'user' or 'admin'
    nickname = db.Column(db.String(80), nullable=True)
    avatar_url = db.Column(db.String(512), nullable=True)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    def __repr__(self):
        return f'<User {self.username}>'

    @property
    def display_name(self):
        """显示昵称，没有昵称则显示用户名"""
        return (self.nickname or '').strip() or self.username

    @property
    def fallback_avatar(self):
        """生成默认的占位头像 (Dicebear版，更美观且稳定)"""
        # 使用 identicon 风格，seed 使用用户名确保每个用户默认头像不同但固定
        return f"https://api.dicebear.com/7.x/identicon/svg?seed={quote(self.username)}"

    @property
    def display_avatar(self):
        """
        核心逻辑：只要数据库里存了 avatar_url，就直接返回。
        """
        # print(f"DEBUG: 用户 {self.username} 的 avatar_url 是: {self.avatar_url}")
        if self.avatar_url and self.avatar_url.strip():
            return self.avatar_url
        return f"https://api.dicebear.com/7.x/identicon/svg?seed={quote(self.username)}"

    @property
    def get_avatar(self):
        return self.display_avatar



    # 如果你还想保留你那个 SVG 版的 fallback，可以将 fallback_avatar 改回下面这个：
    """
    @property
    def fallback_avatar(self):
        ch = (self.display_name[:1] or 'U').upper()
        svg = (
            "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'>"
            "<rect width='100' height='100' rx='50' fill='%23182233'/>"
            "<circle cx='50' cy='38' r='18' fill='%2358a6ff'/>"
            "<rect x='22' y='62' width='56' height='24' rx='12' fill='%2358a6ff'/>"
            f"<text x='50' y='85' text-anchor='middle' font-size='16' fill='%23c9d1d9' font-family='Arial'>{ch}</text>"
            "</svg>"
        )
        return "data:image/svg+xml;utf8," + quote(svg)
    """

class Submission(db.Model):
    __tablename__ = 'submission'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(db.String(36), db.ForeignKey('user.id'), nullable=False)
    pid = db.Column(db.String(100), nullable=False)
    lang = db.Column(db.String(50), nullable=False)
    code = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(50), nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    user = db.relationship('User', backref=db.backref('submissions', lazy='dynamic', cascade='all, delete-orphan'))


class CommunityPost(db.Model):
    __tablename__ = 'community_post'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(db.String(36), db.ForeignKey('user.id'), nullable=False)
    content = db.Column(db.Text, nullable=False, default='')
    like_count = db.Column(db.Integer, nullable=False, default=0)
    comment_count = db.Column(db.Integer, nullable=False, default=0)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)

    user = db.relationship('User', backref=db.backref('community_posts', lazy='dynamic', cascade='all, delete-orphan'))


class CommunityPostImage(db.Model):
    __tablename__ = 'community_post_image'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    post_id = db.Column(db.Integer, db.ForeignKey('community_post.id'), nullable=False)
    image_url = db.Column(db.String(512), nullable=False)
    sort_order = db.Column(db.Integer, nullable=False, default=0)

    post = db.relationship('CommunityPost', backref=db.backref('images', lazy='joined', cascade='all, delete-orphan'))


class CommunityPostLike(db.Model):
    __tablename__ = 'community_post_like'
    __table_args__ = (
        UniqueConstraint('post_id', 'user_id', name='uq_post_user_like'),
    )

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    post_id = db.Column(db.Integer, db.ForeignKey('community_post.id'), nullable=False)
    user_id = db.Column(db.String(36), db.ForeignKey('user.id'), nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    post = db.relationship('CommunityPost', backref=db.backref('likes', lazy='dynamic', cascade='all, delete-orphan'))
    user = db.relationship('User', backref=db.backref('community_likes', lazy='dynamic', cascade='all, delete-orphan'))


class CommunityPostComment(db.Model):
    __tablename__ = 'community_post_comment'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    post_id = db.Column(db.Integer, db.ForeignKey('community_post.id'), nullable=False)
    user_id = db.Column(db.String(36), db.ForeignKey('user.id'), nullable=False)
    reply_to_comment_id = db.Column(db.Integer, db.ForeignKey('community_post_comment.id'), nullable=True)
    reply_to_user_id = db.Column(db.String(36), db.ForeignKey('user.id'), nullable=True)
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    post = db.relationship('CommunityPost', backref=db.backref('comments', lazy='dynamic', cascade='all, delete-orphan'))
    user = db.relationship('User', foreign_keys=[user_id], backref=db.backref('community_comments', lazy='dynamic', cascade='all, delete-orphan'))
    reply_to_user = db.relationship('User', foreign_keys=[reply_to_user_id])
