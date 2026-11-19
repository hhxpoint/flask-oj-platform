# 在线判题系统增强功能开发文档

本文档详细介绍了为该在线判题（Online Judge）项目添加的用户认证、管理员后台和实时PK三大核心功能的开发细节，并指导如何正确启动和运行本项目。

## 1. 项目启动指南

**核心要点：请务必通过根目录下的 `run.py` 文件来启动应用，而不是直接运行 `pro/app.py`。**

### 1.1. 为什么使用 `run.py`？

在开发过程中，项目结构变得更加模块化，我们将不同的功能（如认证、管理、PK）拆分到了不同的文件中（`auth.py`, `admin.py`, `pk.py`）。这导致主应用文件 `pro/app.py` 需要从其父目录导入这些模块。

直接运行 `python pro/app.py` 会导致 Python 解释器无法找到这些模块，从而抛出 `ImportError` 或 `ModuleNotFoundError`。

为了解决这个问题，我们创建了 `run.py` 作为项目的**唯一启动入口**。它的主要作用是：
1.  在启动 Flask 应用之前，正确地设置 Python 的模块搜索路径 (`sys.path`)。
2.  在应用启动前，确保数据库所在的 `pro/instance` 文件夹存在，避免了数据库文件创建失败的问题。

### 1.2. 如何运行？

1.  **安装依赖**：
    首先，请确保您已经安装了所有必需的 Python 包。在项目根目录下运行：
    ```bash
    # 假设您的虚拟环境在 .venv 文件夹
    .venv/Scripts/python.exe -m pip install -r pro/requirements.txt
    ```

2.  **启动服务**：
    然后，通过 `run.py` 启动 Flask 开发服务器：
    ```bash
    .venv/Scripts/python.exe run.py
    ```

3.  **访问应用**：
    启动成功后，您会在终端看到类似以下的输出：
    ```
     * Running on http://127.0.0.1:5001
    ```
    在浏览器中打开 `http://127.0.0.1:5001` 即可访问网站。

---

## 2. 功能开发细节

### 2.1. 项目结构变更

为了支持新功能，我们引入了以下核心文件和目录：

-   `run.py`: **项目启动脚本**。
-   `pro/requirements.txt`: 新增的 Python 依赖库。
-   `pro/models.py`: 定义数据库模型（`User` 表）。
-   `pro/security.py`: 包含密码加密和 Token 生成等安全相关的工具函数。
-   `pro/auth.py`: 处理用户注册、登录、登出的蓝图（Blueprint）。
-   `pro/admin.py`: 处理管理员功能的蓝图。
-   `pro/pk.py`: 处理实时 PK 功能的蓝图和核心逻辑。
-   `pro/instance/app.db`: SQLite 数据库文件，存放用户数据。
-   `templates/login.html`, `templates/register.html`: 登录和注册页面。
-   `templates/admin/`: 存放管理员后台相关页面的目录。

### 2.2. 用户认证系统

这是一个完整的、基于服务器会话的用户系统。

-   **数据库模型 (`models.py`)**:
    -   创建了一个 `User` 模型，包含 `id`, `username`, `password_hash`, `role`（角色）等字段。
    -   使用 `Flask-SQLAlchemy` 进行 ORM 操作，数据库为轻量级的 SQLite。

-   **安全与会话 (`security.py` & `app.py`)**:
    -   用户密码使用 `werkzeug.security` 的 `generate_password_hash` 进行加盐哈希处理，确保密码安全。
    -   用户登录后，服务器不会在后端存储 session，而是生成一个**加密且有时间戳签名**的 Token（使用 `itsdangerous` 库）。
    -   这个 Token 被设置在客户端的 `HttpOnly` Cookie 中。这种方式是无状态的（Stateless），既安全又能有效防止 XSS 攻击。
    -   每次用户请求时，`@app.before_request` 装饰的钩子函数会验证并解析这个 Token，将用户信息加载到 `g.user` 中，供后续的视图函数使用。

-   **认证流程 (`auth.py`)**:
    -   提供了 `/login`, `/register`, `/logout` 三个路由。
    -   注册时，对密码进行哈希处理后存入数据库。
    -   登录时，验证用户名和密码，成功后生成 Token 并写入 Cookie。
    -   登出时，清除对应的 Cookie。

### 2.3. 管理员功能

-   **角色系统**:
    -   `User` 模型中增加了 `role` 字段，目前支持 `user` 和 `admin` 两种角色。
    -   为了方便首次部署，**第一个成功注册的用户将自动被赋予 `admin` 权限**。

-   **访问控制 (`admin.py`)**:
    -   创建了一个 `@admin_required` 装饰器。在需要管理员权限的路由上使用此装饰器，可以有效拦截非管理员的访问。

-   **管理后台 (`admin.py` & `templates/admin/`)**:
    -   提供了一个 `/admin` 路径下的管理面板。
    -   管理员可以查看所有用户的列表（带分页功能），并可以修改其他用户的角色。

### 2.4. 实时 PK 模式

为了在不引入 WebSocket 或其他复杂技术栈的前提下实现实时对战，我们采用了一种轻量级、高效的方案。

-   **后端架构 (`pk.py`)**:
    -   **内存存储**: 所有 PK 房间的状态（包括玩家、题目、开始时间、结果等）都存储在服务器的一个全局字典 `pk_rooms` 中。这避免了频繁的数据库读写，大大提高了响应速度。
    -   **线程安全**: 使用 `threading.Lock` 来确保在多用户并发请求时，对 `pk_rooms` 字典的读写是安全的。
    -   **RESTful API**: 提供了一套清晰的 API 接口：
        -   `/api/pk/create`: 创建房间，生成唯一邀请码。
        -   `/api/pk/join`: 加入房间，开始对战。
        -   `/api/pk/state/<room_code>`: 获取指定房间的最新状态。
        -   `/api/pk/submit`: 在 PK 模式下提交代码。

-   **前端实现 (`workspace.html`)**:
    -   **短轮询 (Short Polling)**: 前端在进入 PK 状态后，会启动一个定时器，每隔 2 秒钟调用一次 `/api/pk/state/...` 接口。
    -   **动态更新**: 根据从后端获取的最新状态，前端 JavaScript 会实时更新对战界面，包括：双方的提交结果（AC/WA 等）、比赛剩余时间、最终的胜利者等。
    -   **智能提交**: 原有的“运行”按钮被赋予了新的逻辑。它会判断当前是否处于 PK 模式：如果是，则调用 PK 提交接口；否则，执行普通的代码评测。

这种“后端内存存储 + 前端定时轮询”的模式，在小规模并发下（如几十个同时进行的PK房间）表现优异，且易于理解和维护。
