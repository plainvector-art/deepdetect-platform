import sys
import os
import subprocess

def main():
    print("Launching AI Deepfake & Scam Detection Platform Services...")
    
    backend_dir = os.path.join(os.path.dirname(__file__), "..", "backend")
    
    # 1. Run demo seeder
    seeder_script = os.path.join(os.path.dirname(__file__), "seed_demo_data.py")
    subprocess.run([sys.executable, seeder_script], check=True)

    print("Starting FastAPI Server on http://127.0.0.1:8000...")
    subprocess.run([sys.executable, "-m", "uvicorn", "app.main:app", "--host", "127.0.0.1", "--port", "8000"], cwd=backend_dir)

if __name__ == "__main__":
    main()
