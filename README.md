# Flask OJ · 在线判题系统

> 一个功能完整的 Flask 在线判题系统：题库浏览、代码编辑/提交、C++/Python 评测、用户注册登录、管理员后台、实时 PK 对战、个人主页/头像/社区。适合作为 Java/Python Web 课程设计参考。

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python)
![Flask](https://img.shields.io/badge/Flask-3-000000?logo=flask&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-3-003B57?logo=sqlite&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-2F6B5F)

---

## 界面

![题库首页](docs/screenshots/home.png)

---

## 功能

- 题库列表（按题目目录自动加载）
- 题目详情 / Markdown 渲染
- 代码编辑与提交（C++ / Python）
- 评测机：编译、运行、超时/错误/答案比对
- 用户注册 / 登录 / 登出（签名 Cookie）
- 个人主页、头像上传、音乐播放器
- 社区帖子/评论（可选）
- 管理员后台：用户列表、角色管理、题目/数据管理
- 实时 PK：创建房间、邀请码加入、2 秒轮询比分
- 首页统计/难度标签

---

## 技术栈

| 模块 | 技术 |
|---|---|
| Web | Flask 3、Jinja2、Flask-SQLAlchemy |
| 认证 | Werkzeug 密码哈希、itsdangerous 签名 Token、HttpOnly Cookie |
| 判题 | 子进程 + 临时目录 + 超时/内存限制 |
| 数据库 | SQLite（`instance/app.db`） |
| 前端 | 原生 HTML/CSS/JS、Monaco/CodeMirror（视模板） |
| 实时 PK | 内存房间 + 短轮询（无 WebSocket 依赖） |

---

## 快速开始

### 1. 环境

- Python 3.10+
- 评测机需要 `g++`、`python3`

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
pip install -r pro/requirements.txt
```

### 2. 启动

```bash
# 在仓库根目录执行（必须通过 pro/run.py，保证 pro 包可导入）
python pro/run.py
```

打开 <http://127.0.0.1:5001>。

> 第一次启动会自动创建 SQLite 数据库；第一个注册用户自动成为管理员。

### 3. 测试

```bash
python -m py_compile pro/*.py
# 启动后
curl http://127.0.0.1:5001/
```

手工验收：

- [ ] 首页题库列表正常
- [ ] 注册/登录/登出
- [ ] 题目详情、代码编辑
- [ ] 提交正确代码 → AC
- [ ] 错误代码 → WA / CE
- [ ] 管理员后台可查看用户
- [ ] PK 创建/加入/轮询状态

---

## 目录结构

```text
flask-oj-platform/
├── pro/
│   ├── run.py            # 启动入口
│   ├── app.py            # Flask 应用工厂
│   ├── auth.py           # 登录/注册
│   ├── admin.py          # 管理后台
│   ├── pk.py             # 实时 PK
│   ├── judger.py         # 编译/运行/判题
│   ├── models.py         # SQLAlchemy 模型
│   ├── security.py       # 密码/Token
│   ├── problems/         # 题目与测试数据
│   ├── templates/        # Jinja2 页面
│   └── web/              # CSS/JS/静态资源
├── docs/screenshots/
├── requirements.txt -> pro/requirements.txt
└── README.md
```

---

## 安全说明

- 密码使用 `generate_password_hash` 加盐哈希；Token 使用 `itsdangerous` 签名。
- **生产环境必须**：关闭 `debug`、使用 WSGI 服务器（gunicorn/uwsgi）、限制上传大小、隔离判题进程、加 CSRF/限流。
- 原项目中的 `web/music`、用户头像、社区图片、`instance/app.db` 未纳入仓库，避免版权/隐私问题。
- 种子测试数据仅为算法题示例。

---

<!-- project-chart:start -->

## Project Composition

<a href="assets/project-composition.svg"><img src="assets/project-composition.svg" alt="File type composition of hhxpoint/flask-oj-platform" width="100%"></a>

<sub>547 files by type · snapshot 2026-12-02</sub>
<!-- project-chart:end -->

## License

MIT License，详见 [LICENSE](LICENSE)。

