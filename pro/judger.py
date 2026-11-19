import subprocess, os, uuid, shutil, json, zipfile, time

def read_file(path):
    try:
        with open(path, 'r', encoding='utf-8') as f:
            return f.read().strip()
    except:
        return ""

def truncate_str(s, max_len=1000):
    if not s: return ""
    return s if len(s) <= max_len else s[:max_len] + "\n... [Truncated]"

def judge_submission(pid, lang, code, user_id=None):
    # 路径调整
    base_dir = os.path.dirname(__file__)
    problem_dir = os.path.join(base_dir, 'problems', pid)
    
    try:
        with open(os.path.join(problem_dir, "config.json"), 'r', encoding='utf-8') as f:
            config = json.load(f)
    except:
        return {"status": "SE", "message": "Problem configuration error"}

    time_limit_sec = config.get("time_limit", 1000) / 1000.0
    test_cases = config.get("test_cases", 0)

    uid = str(uuid.uuid4())[:8]
    # 临时工作目录，使用 instance 文件夹会更可靠
    work_dir = os.path.join(base_dir, 'instance', f"judge_{uid}")
    data_dir = os.path.join(work_dir, "data")
    os.makedirs(work_dir, exist_ok=True)
    os.makedirs(data_dir, exist_ok=True)
    
    executable = ""
    compile_err = ""

    try:
        zip_path = os.path.join(problem_dir, "data.zip")
        if os.path.exists(zip_path):
            with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                zip_ref.extractall(data_dir)
        else:
            # 如果没有 data.zip，则认为测试数据和题目描述在同一目录
            # 这种情况在你的旧版逻辑中似乎存在，予以保留
            data_dir = problem_dir 

        if lang == "cpp":
            src = os.path.join(work_dir, "main.cpp")
            exe_name = "a.out.exe" if os.name == 'nt' else 'a.out'
            executable = os.path.join(work_dir, exe_name)
            with open(src, "w", encoding='utf-8') as f: f.write(code)
            c = subprocess.run(["g++", src, "-std=c++17", "-O2", "-o", executable], capture_output=True, text=True, timeout=10)
            if c.returncode != 0: compile_err = c.stderr
        elif lang == "java":
            src = os.path.join(work_dir, "Main.java")
            with open(src, "w", encoding='utf-8') as f: f.write(code)
            c = subprocess.run(["javac", "-d", work_dir, src], capture_output=True, text=True, timeout=10)
            if c.returncode != 0: compile_err = c.stderr
            executable = "java"
        elif lang == "python":
            src = os.path.join(work_dir, "main.py")
            with open(src, "w", encoding='utf-8') as f: f.write(code)
            executable = shutil.which("python") or shutil.which("python3")
            if not executable:
                return {"status": "SE", "message": "Python interpreter not found"}
        elif lang == "go":
            src = os.path.join(work_dir, "main.go")
            with open(src, "w", encoding='utf-8') as f: f.write(code)
            exe_name = "main_go.exe" if os.name == 'nt' else 'main_go'
            executable = os.path.join(work_dir, exe_name)
            # go_cmd = shutil.which("go")
            go_cmd = "/usr/local/go/bin/go"
            if not go_cmd:
                return {"status": "CE", "message": "Go compiler not found. Please install Go and ensure 'go' is in PATH."}
            c = subprocess.run([go_cmd, "build", "-o", executable, src], capture_output=True, text=True, timeout=15)
            if c.returncode != 0: compile_err = c.stderr
        elif lang == "rust":
            src = os.path.join(work_dir, "main.rs")
            with open(src, "w", encoding='utf-8') as f: f.write(code)
            exe_name = "main_rust.exe" if os.name == 'nt' else 'main_rust'
            executable = os.path.join(work_dir, exe_name)
            # rustc_cmd = shutil.which("rustc")
            rustc_cmd = "/home/point/.cargo/bin/rustc"
            if not rustc_cmd:
                return {"status": "CE", "message": "Rust compiler not found. Please install Rust and ensure 'rustc' is in PATH."}
            c = subprocess.run([rustc_cmd, src, "-O", "-o", executable], capture_output=True, text=True, timeout=15)
            if c.returncode != 0: compile_err = c.stderr
        else:
            return {"status": "SE", "message": f"Unsupported language: {lang}"}

        if compile_err:
            return {"status": "CE", "message": compile_err}

        for i in range(1, test_cases + 1):
            in_file = os.path.join(data_dir, f"{i}.in")
            ans_file = os.path.join(data_dir, f"{i}.out")
            if not os.path.exists(in_file) or not os.path.exists(ans_file):
                return {"status": "SE", "fail_case": i, "message": f"Data missing: case {i}"}

            in_data = read_file(in_file)
            expected_output = read_file(ans_file)

            try:
                if lang == "cpp": cmd = [executable]
                elif lang == "python": cmd = [executable, src]
                elif lang == "java": cmd = [executable, "-cp", work_dir, "Main"]
                elif lang == "go": cmd = [executable]
                elif lang == "rust": cmd = [executable]

                # --- 记录执行时间 ---
                start_time = time.time()
                r = subprocess.run(cmd, input=in_data, capture_output=True, text=True, timeout=time_limit_sec)
                end_time = time.time()
                
                runtime_ms = int((end_time - start_time) * 1000)
                user_output = r.stdout.strip()
                
                if r.returncode != 0:
                    return {"status": "RE", "fail_case": i, "runtime": runtime_ms, "error": truncate_str(r.stderr.strip())}
                
                if user_output.strip().replace('\r\n', '\n') != expected_output.strip().replace('\r\n', '\n'):
                    return {
                        "status": "WA", "fail_case": i, "runtime": runtime_ms,
                        "input": truncate_str(in_data),
                        "expected": truncate_str(expected_output),
                        "actual": truncate_str(user_output)
                    }

            except subprocess.TimeoutExpired:
                return {"status": "TLE", "fail_case": i, "runtime": int(time_limit_sec * 1000),
                
                "input": truncate_str(in_data) # <--- 新增：告诉前端哪个输入超时了
                }
            except Exception as e:
                return {"status": "SE", "fail_case": i, "message": str(e)}

        return {"status": "AC", "runtime": runtime_ms}

    finally:
        shutil.rmtree(work_dir, ignore_errors=True)