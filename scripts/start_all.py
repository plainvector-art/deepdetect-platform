import sys
import os
import time
import subprocess

def main():
    print("==========================================================", flush=True)
    print("  DeepDetect AI - Enterprise Deepfake Platform Launcher  ", flush=True)
    print("==========================================================", flush=True)
    
    root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    backend_dir = os.path.join(root_dir, "backend")
    frontend_dir = os.path.join(root_dir, "frontend")

    # 1. Run demo seeder
    seeder_script = os.path.join(os.path.dirname(__file__), "seed_demo_data.py")
    if os.path.exists(seeder_script):
        print("[1/3] Seeding demo database records...", flush=True)
        try:
            subprocess.run([sys.executable, seeder_script], cwd=root_dir, check=False)
        except Exception as e:
            print(f"Warning: Seeder note: {e}", flush=True)

    # 2. Launch FastAPI Backend
    print("[2/3] Launching FastAPI Backend API Server on http://127.0.0.1:8000 ...", flush=True)
    env = os.environ.copy()
    env["PYTHONPATH"] = backend_dir
    env["PYTHONUNBUFFERED"] = "1"
    backend_proc = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "app.main:app", "--host", "127.0.0.1", "--port", "8000"],
        cwd=backend_dir,
        env=env
    )

    # 3. Launch Next.js Frontend
    print("[3/3] Launching Next.js Web Dashboard on http://localhost:3000 ...", flush=True)
    cmd_npm = "npm.cmd" if os.name == "nt" else "npm"
    frontend_proc = subprocess.Popen(
        [cmd_npm, "run", "dev"],
        cwd=frontend_dir,
        env=env
    )

    print("\n----------------------------------------------------------", flush=True)
    print("  DeepDetect Platform Live!", flush=True)
    print("  - Web Dashboard:     http://localhost:3000", flush=True)
    print("  - Forensic Scanner:  http://localhost:3000/scan", flush=True)
    print("  - Scan History:      http://localhost:3000/history", flush=True)
    print("  - OpenAPI Docs:      http://127.0.0.1:8000/docs", flush=True)
    print("----------------------------------------------------------\n", flush=True)

    try:
        while True:
            time.sleep(2)
            if backend_proc.poll() is not None:
                print("Restarting FastAPI Backend process...", flush=True)
                backend_proc = subprocess.Popen(
                    [sys.executable, "-m", "uvicorn", "app.main:app", "--host", "127.0.0.1", "--port", "8000"],
                    cwd=backend_dir,
                    env=env
                )
            if frontend_proc.poll() is not None:
                print("Restarting Next.js Frontend process...", flush=True)
                frontend_proc = subprocess.Popen(
                    [cmd_npm, "run", "dev"],
                    cwd=frontend_dir,
                    env=env
                )
    except KeyboardInterrupt:
        print("\nShutting down DeepDetect services...", flush=True)
        backend_proc.terminate()
        frontend_proc.terminate()

if __name__ == "__main__":
    main()



