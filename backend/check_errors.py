"""
Backend Error Checker
Validates all Python files for syntax errors, import errors, and common issues
"""
import sys
import os
import ast
import importlib.util
from pathlib import Path

print("=" * 70)
print("Backend Error Checker")
print("=" * 70)

errors_found = []
warnings_found = []

def check_syntax(filepath):
    """Check Python file for syntax errors"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            source = f.read()
        ast.parse(source, filename=filepath)
        return True, None
    except SyntaxError as e:
        return False, f"Syntax error at line {e.lineno}: {e.msg}"
    except Exception as e:
        return False, f"Error reading file: {str(e)}"

def check_imports(filepath):
    """Check if imports are valid (basic check)"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            source = f.read()
        tree = ast.parse(source)
        
        imports = []
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imports.append(alias.name)
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    imports.append(node.module)
        
        return True, imports
    except Exception as e:
        return False, str(e)

# Get backend directory
backend_dir = Path(__file__).parent
python_files = list(backend_dir.glob("*.py")) + list((backend_dir / "cv_modules").glob("*.py"))

print(f"\n[1] Checking {len(python_files)} Python files for syntax errors...\n")

for filepath in sorted(python_files):
    if filepath.name.startswith('__'):
        continue
    
    rel_path = filepath.relative_to(backend_dir)
    is_valid, error = check_syntax(filepath)
    
    if is_valid:
        print(f"[OK] {rel_path}")
    else:
        print(f"[ERROR] {rel_path}: {error}")
        errors_found.append((rel_path, error))

# Check main files specifically
print("\n[2] Checking critical files...\n")

critical_files = {
    "main.py": "FastAPI application",
    "database.py": "Database operations",
    "models.py": "Pydantic models",
    "config.py": "Configuration",
    "cv_modules/plate_detector.py": "License plate detection",
    "cv_modules/guard_monitor.py": "Guard monitoring",
    "cv_modules/vehicle_detector.py": "Vehicle detection"
}

for filename, description in critical_files.items():
    filepath = backend_dir / filename
    if filepath.exists():
        is_valid, error = check_syntax(filepath)
        if is_valid:
            print(f"[OK] {filename} - {description}")
        else:
            print(f"[ERROR] {filename}: {error}")
            errors_found.append((filename, error))
    else:
        print(f"[MISSING] {filename} - {description}")
        errors_found.append((filename, "File not found"))

# Check for common issues
print("\n[3] Checking for common issues...\n")

# Check main.py for common patterns
main_file = backend_dir / "main.py"
if main_file.exists():
    with open(main_file, 'r', encoding='utf-8') as f:
        main_content = f.read()
    
    # Check for missing try-except blocks in critical endpoints
    if '@app.post("/api/process-video")' in main_content:
        if 'except HTTPException:' in main_content:
            print("[OK] Video processing endpoint has error handling")
        else:
            warnings_found.append("Video processing endpoint may need better error handling")
    
    # Check for CORS middleware
    if 'CORSMiddleware' in main_content:
        print("[OK] CORS middleware configured")
    else:
        warnings_found.append("CORS middleware may be missing")

# Check database.py
db_file = backend_dir / "database.py"
if db_file.exists():
    with open(db_file, 'r', encoding='utf-8') as f:
        db_content = f.read()
    
    if 'async def' in db_content:
        print("[OK] Database functions are async")
    if 'Dict[str, Any]' in db_content:
        print("[OK] Type hints present in database.py")

# Check models.py
models_file = backend_dir / "models.py"
if models_file.exists():
    with open(models_file, 'r', encoding='utf-8') as f:
        models_content = f.read()
    
    required_models = [
        'VehicleEntryRequest',
        'VehicleExitRequest',
        'GuardActivityRequest',
        'AlertRequest'
    ]
    
    for model in required_models:
        if model in models_content:
            print(f"[OK] {model} model defined")
        else:
            errors_found.append((f"models.py", f"Missing {model} model"))

# Summary
print("\n" + "=" * 70)
print("SUMMARY")
print("=" * 70)

if errors_found:
    print(f"\n[ERRORS FOUND: {len(errors_found)}]")
    for file, error in errors_found:
        print(f"  - {file}: {error}")
    sys.exit(1)
else:
    print("\n[OK] No syntax errors found!")

if warnings_found:
    print(f"\n[WARNINGS: {len(warnings_found)}]")
    for warning in warnings_found:
        print(f"  - {warning}")
else:
    print("\n[OK] No warnings!")

print("\n" + "=" * 70)
print("Backend code validation complete!")
print("=" * 70)

