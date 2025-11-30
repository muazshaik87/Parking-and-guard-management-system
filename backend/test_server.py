"""
Simple test script to check if backend can start
Run this to diagnose connection issues
"""
import sys
import os

print("=" * 60)
print("Backend Server Diagnostic Test")
print("=" * 60)

# Test 1: Check Python version
print("\n[1] Checking Python version...")
print(f"Python version: {sys.version}")
if sys.version_info < (3, 9):
    print("[X] ERROR: Python 3.9+ required")
    sys.exit(1)
else:
    print("[OK] Python version OK")

# Test 2: Check if we're in the right directory
print("\n[2] Checking directory...")
print(f"Current directory: {os.getcwd()}")
if not os.path.exists("main.py"):
    print("[X] ERROR: main.py not found. Make sure you're in the backend directory")
    sys.exit(1)
else:
    print("[OK] main.py found")

# Test 3: Check virtual environment
print("\n[3] Checking virtual environment...")
if hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
    print("[OK] Virtual environment is active")
else:
    print("[!] WARNING: Virtual environment may not be active")
    print("   Run: venv\\Scripts\\activate (Windows) or source venv/bin/activate (Linux/Mac)")

# Test 4: Check critical imports
print("\n[4] Testing imports...")
try:
    import fastapi
    print("[OK] FastAPI imported")
except ImportError as e:
    print(f"[X] ERROR: FastAPI not installed: {e}")
    print("   Run: pip install -r requirements.txt")
    sys.exit(1)

try:
    import uvicorn
    print("[OK] Uvicorn imported")
except ImportError as e:
    print(f"[X] ERROR: Uvicorn not installed: {e}")
    print("   Run: pip install -r requirements.txt")
    sys.exit(1)

try:
    from config import settings
    print("[OK] Config imported")
except Exception as e:
    print(f"[X] ERROR: Config import failed: {e}")
    sys.exit(1)

try:
    from database import db
    print("[OK] Database imported")
except Exception as e:
    print(f"[!] WARNING: Database import failed: {e}")
    print("   This might be OK if using in-memory mode")

# Test 5: Check port availability
print("\n[5] Checking port 8000...")
import socket
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
result = sock.connect_ex(('localhost', 8000))
sock.close()

if result == 0:
    print("[!] WARNING: Port 8000 is already in use!")
    print("   Another process might be using it, or server is already running")
    print("   Try: netstat -ano | findstr :8000 (Windows)")
    print("   Or: lsof -i :8000 (Linux/Mac)")
else:
    print("[OK] Port 8000 is available")

# Test 6: Try to create app (without starting server)
print("\n[6] Testing FastAPI app creation...")
try:
    from main import app
    print("[OK] FastAPI app created successfully")
except Exception as e:
    print(f"[X] ERROR: Failed to create app: {e}")
    print("\nFull error details:")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print("\n" + "=" * 60)
print("[OK] All basic tests passed!")
print("=" * 60)
print("\nYou can now try starting the server with:")
print("  python main.py")
print("\nIf it still doesn't work, check the error messages above.")
print("=" * 60)

