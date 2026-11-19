# Linux 下安装 Go / Rust（面向本项目）

本文给你一套可以直接在终端执行的命令，用法类似你之前安装 gcc 的方式。

## 1. 先准备基础编译环境

Ubuntu / Debian:
```bash
sudo apt update
sudo apt install -y build-essential curl wget git pkg-config
```

CentOS / RHEL / Rocky / AlmaLinux:
```bash
sudo dnf groupinstall -y "Development Tools"
sudo dnf install -y curl wget git pkgconfig
```

Arch Linux:
```bash
sudo pacman -Syu --noconfirm
sudo pacman -S --noconfirm base-devel curl wget git pkgconf
```

## 2. 安装 Go（推荐官方二进制方式）

```bash
cd /tmp
wget https://go.dev/dl/go1.22.5.linux-amd64.tar.gz
sudo rm -rf /usr/local/go
sudo tar -C /usr/local -xzf go1.22.5.linux-amd64.tar.gz
```

写入环境变量（bash）：
```bash
echo 'export PATH=/usr/local/go/bin:$PATH' >> ~/.bashrc
source ~/.bashrc
```

验证：
```bash
go version
```

## 3. 安装 Rust（推荐 rustup）

```bash
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh -s -- -y
source "$HOME/.cargo/env"
```

验证：
```bash
rustc --version
cargo --version
```

## 4. 给本项目做一次运行前检查

在项目根目录（包含 `pro/`）执行：
```bash
which go
which rustc
python -m pro.run
```

如果 `which go` 或 `which rustc` 没输出路径，说明 PATH 还没生效，重新登录终端或再次 `source ~/.bashrc`。

## 5. 关于“借用 venv”

`venv` 是 Python 虚拟环境，不能真正安装 Go/Rust 编译器本体。

你可以这样理解：
- `venv` 负责隔离 Python 依赖（Flask/SQLAlchemy 等）
- Go/Rust 编译器需要通过系统包管理器、官方二进制、或 rustup 安装

推荐做法：
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r pro/requirements.txt
python -m pro.run
```

然后确保系统里已有 `go` 和 `rustc`，本项目就能在判题与本地运行中使用它们。



你这个现象本质是：服务进程启动时的 PATH 里没有 Rust 路径，所以代码里的 which 找不到 rustc。

你要改的位置就在这里：

Go 路径查找在 judger.py:71
Rust 路径查找在 judger.py:81
可选方案一（最直接，按你说的“指定路径”）：

把 judger.py:71 的 go_cmd = shutil.which("go") 改成 go_cmd = "/usr/local/go/bin/go"
把 judger.py:81 的 rustc_cmd = shutil.which("rustc") 改成 rustc_cmd = "/home/point/.cargo/bin/rustc"
可选方案二（更推荐，代码不用硬编码）：

改你启动 OJ 服务的脚本或 tmux 启动命令，在启动 Python 前先设置：
export PATH="/usr/local/go/bin:$HOME/.cargo/bin:$PATH"
source "$HOME/.cargo/env"
然后重启服务进程（重点：必须重启，已有进程不会继承新 PATH）
你现在是在 tmux 里跑服务，最常见就是 tmux 会话开得早，没加载到 cargo 环境。
所以如果你不想改代码，就去改 tmux 启动命令那一行；如果想一劳永逸不受环境影响，就按方案一在 judger.py:71 和 judger.py:81 直接写绝对路径。

我最后选了方案2