import os
import sys
import sqlite3

# 将项目的上一级目录加入 sys.path，确保可以导入 pro 包
PROJECT_PARENT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_PARENT not in sys.path:
    sys.path.insert(0, PROJECT_PARENT)

from pro.app import create_app
from pro.models import db

# 在创建数据库之前，确保 instance 文件夹存在
instance_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'instance')
os.makedirs(instance_path, exist_ok=True)

app = create_app(instance_path)


def ensure_user_profile_columns(db_path):
    if not os.path.exists(db_path):
        return
    conn = sqlite3.connect(db_path)
    try:
        cur = conn.cursor()
        cur.execute("PRAGMA table_info(user)")
        cols = {row[1] for row in cur.fetchall()}
        if 'nickname' not in cols:
            cur.execute("ALTER TABLE user ADD COLUMN nickname VARCHAR(80)")
        if 'avatar_url' not in cols:
            cur.execute("ALTER TABLE user ADD COLUMN avatar_url VARCHAR(512)")
        conn.commit()
    finally:
        conn.close()


def ensure_community_comment_columns(db_path):
    if not os.path.exists(db_path):
        return
    conn = sqlite3.connect(db_path)
    try:
        cur = conn.cursor()
        cur.execute("PRAGMA table_info(community_post_comment)")
        cols = {row[1] for row in cur.fetchall()}
        if not cols:
            conn.commit()
            return
        if 'reply_to_comment_id' not in cols:
            cur.execute("ALTER TABLE community_post_comment ADD COLUMN reply_to_comment_id INTEGER")
        if 'reply_to_user_id' not in cols:
            cur.execute("ALTER TABLE community_post_comment ADD COLUMN reply_to_user_id VARCHAR(36)")
        conn.commit()
    finally:
        conn.close()

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        ensure_user_profile_columns(os.path.join(app.instance_path, 'app.db'))
        ensure_community_comment_columns(os.path.join(app.instance_path, 'app.db'))
    # 注意：这里的 host 和 port 保持你原有的配置不变
    app.run(host="0.0.0.0", port=5001, debug=True)
