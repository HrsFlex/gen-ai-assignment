# Fix GitHub Large File Error

## Problem
The dataset file `dataset/yellow_tripdata_2016-01.csv` (1.6 GB) exceeds GitHub's 100 MB limit.

## Solution

Run these commands in your **cmd terminal** (the one showing the git error):

### Step 1: Remove the large file from git tracking
```bash
git rm --cached dataset/yellow_tripdata_2016-01.csv
```

### Step 2: Commit the removal
```bash
git commit -m "Remove large dataset from git tracking"
```

### Step 3: Verify .gitignore has the dataset folder
Your `.gitignore` already contains:
```
dataset
```
This is correct ✓

### Step 4: Push to GitHub
```bash
git push -u origin main
```

---

## If Step 1 fails

If you get "pathspec did not match", the file might already be removed. Just commit:
```bash
git commit -m "Update gitignore for dataset"
git push -u origin main
```

---

## Alternative: Force remove from history (if above doesn't work)

If the file is still in git history:
```bash
git filter-branch --force --index-filter "git rm --cached --ignore-unmatch dataset/yellow_tripdata_2016-01.csv" --prune-empty --tag-name-filter cat -- --all
git push -u origin main --force
```

---

## What files WILL be pushed?

✅ Python code (app.py, genai_assistant.py, etc.)
✅ Requirements.txt
✅ .gitignore
✅ README (if you have one)

❌ Dataset (ignored)
❌ .env (ignored)
❌ venv (ignored)
❌ __pycache__ (ignored)

---

## Note
The dataset stays on your local machine - it's just not pushed to GitHub (which is correct, as data files shouldn't be in git repos).
