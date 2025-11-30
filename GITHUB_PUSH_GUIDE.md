# GitHub Push Guide - Step by Step

Complete guide to push your project to GitHub repository.

**Repository**: https://github.com/muazshaik87/Parking-and-guard-management-system

---

## 📋 Prerequisites

1. **Git installed** (check: `git --version`)
2. **GitHub account** (you have: muazshaik87)
3. **Repository created** (you have: Parking-and-guard-management-system)

---

## 🚀 Step-by-Step Commands

### Step 1: Navigate to Project Directory

```bash
cd project
```

### Step 2: Check if Git is Initialized

```bash
git status
```

**If you see**: "fatal: not a git repository"
→ Go to Step 3

**If you see**: File list or "nothing to commit"
→ Skip to Step 6

### Step 3: Initialize Git Repository

```bash
git init
```

### Step 4: Add All Files

```bash
git add .
```

### Step 5: Create Initial Commit

```bash
git commit -m "Initial commit: Parking and Guard Management System"
```

### Step 6: Add Remote Repository

```bash
git remote add origin https://github.com/muazshaik87/Parking-and-guard-management-system.git
```

### Step 7: Check Remote (Optional)

```bash
git remote -v
```

Should show your repository URL.

### Step 8: Push to GitHub

```bash
git push -u origin main
```

**OR if your default branch is `master`:**

```bash
git push -u origin master
```

**If you get an error about branch name**, use:

```bash
git branch -M main
git push -u origin main
```

---

## 🔐 Authentication

### If Asked for Credentials:

**Option 1: Personal Access Token (Recommended)**
1. Go to: https://github.com/settings/tokens
2. Click "Generate new token (classic)"
3. Select scopes: `repo` (full control)
4. Copy the token
5. Use token as password when prompted

**Option 2: GitHub CLI**
```bash
gh auth login
```

**Option 3: SSH Key** (if configured)
```bash
git remote set-url origin git@github.com:muazshaik87/Parking-and-guard-management-system.git
```

---

## ✅ Verification

After pushing, check your repository:
https://github.com/muazshaik87/Parking-and-guard-management-system

You should see all your files!

---

## 🔄 Future Updates

To push changes later:

```bash
git add .
git commit -m "Your commit message"
git push
```

---

## 📝 Complete Command Sequence

Copy and paste these commands one by one:

```bash
cd project
git init
git add .
git commit -m "Initial commit: Parking and Guard Management System"
git branch -M main
git remote add origin https://github.com/muazshaik87/Parking-and-guard-management-system.git
git push -u origin main
```

---

## ⚠️ Troubleshooting

### Error: "remote origin already exists"
```bash
git remote remove origin
git remote add origin https://github.com/muazshaik87/Parking-and-guard-management-system.git
```

### Error: "failed to push some refs"
```bash
git pull origin main --allow-unrelated-histories
git push -u origin main
```

### Error: Authentication failed
- Use Personal Access Token instead of password
- Or set up SSH keys

---

**Ready?** Start with Step 1! 🚀

