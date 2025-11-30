# Project Structure

## Overview

The project has been reorganized into a clear separation between frontend and backend:

```
project/
├── frontend/          # All frontend-related files
│   ├── src/          # React source code
│   ├── package.json  # Frontend dependencies
│   └── ...
│
├── backend/          # All backend-related files
│   ├── main.py       # FastAPI application
│   ├── cv_modules/   # Computer vision modules
│   ├── requirements.txt
│   └── ...
│
└── docs/             # Shared documentation
```

## Directory Details

### Frontend (`frontend/`)

**Location:** `project/frontend/`

**Contains:**
- `src/` - React components and TypeScript source files
- `index.html` - HTML entry point
- `package.json` - Node.js dependencies
- `vite.config.ts` - Vite build configuration
- `tailwind.config.js` - Tailwind CSS configuration
- `tsconfig.json` - TypeScript configuration
- `eslint.config.js` - ESLint configuration
- `postcss.config.js` - PostCSS configuration
- `node_modules/` - Installed npm packages

**To run:**
```bash
cd frontend
npm install    # First time only
npm run dev    # Start development server
```

### Backend (`backend/`)

**Location:** `project/backend/`

**Contains:**
- `main.py` - FastAPI application entry point
- `cv_modules/` - Computer vision modules (YOLOv8, EasyOCR)
- `database.py` - Database operations
- `models.py` - Pydantic models
- `config.py` - Configuration management
- `requirements.txt` - Python dependencies
- `venv/` - Python virtual environment
- `uploads/` - Uploaded snapshots
- Monitoring scripts (entry/exit/guard monitors)

**To run:**
```bash
cd backend
venv\Scripts\activate    # Windows
# OR
source venv/bin/activate  # Linux/Mac
python main.py
```

### Documentation (`docs/`)

**Location:** `project/docs/`

**Contains:**
- `SETUP_GUIDE.md` - Complete setup instructions
- `API_DOCUMENTATION.md` - API reference
- `DATABASE_SCHEMA.sql` - Database setup script
- `REQUIREMENTS_COMPLIANCE_REPORT.md` - Requirements analysis

### Root Files

**Location:** `project/`

**Contains:**
- `README.md` - Main project documentation
- `QUICK_START.md` - Quick start guide
- `TROUBLESHOOTING.md` - Troubleshooting guide
- `BACKEND_START_GUIDE.md` - Backend startup guide
- `PERFORMANCE_OPTIMIZATIONS.md` - Performance tips

## Migration Summary

### What Changed

✅ **Moved to `frontend/`:**
- `src/` directory
- `index.html`
- `package.json` and `package-lock.json`
- `vite.config.ts`
- `tailwind.config.js`
- `tsconfig.*.json` files
- `eslint.config.js`
- `postcss.config.js`
- `node_modules/`

✅ **Stayed in `backend/`:**
- All Python files
- `cv_modules/`
- `requirements.txt`
- `venv/`
- `uploads/`

✅ **Stayed in root:**
- `docs/` directory
- Documentation markdown files
- `README.md`

### What to Update

**If you have existing scripts or references:**

1. **Frontend commands** - Now run from `frontend/`:
   ```bash
   # Old: cd project && npm run dev
   # New: cd project/frontend && npm run dev
   ```

2. **Backend commands** - Still run from `backend/`:
   ```bash
   cd project/backend && python main.py
   ```

3. **Import paths** - No changes needed (relative imports still work)

## Benefits of This Structure

1. **Clear Separation** - Frontend and backend are completely separate
2. **Easy Deployment** - Can deploy frontend and backend independently
3. **Better Organization** - All related files are grouped together
4. **Standard Structure** - Follows common project organization patterns
5. **Easier Collaboration** - Frontend and backend developers can work independently

## Quick Commands

### Start Backend
```bash
cd project/backend
venv\Scripts\activate    # Windows
python main.py
```

### Start Frontend
```bash
cd project/frontend
npm install    # First time only
npm run dev
```

### Install Dependencies

**Backend:**
```bash
cd project/backend
pip install -r requirements.txt
```

**Frontend:**
```bash
cd project/frontend
npm install
```

## Notes

- All file paths in the code remain the same (relative imports)
- Configuration files have been moved but their contents are unchanged
- Documentation has been updated to reflect the new structure
- Both frontend and backend can be run independently

