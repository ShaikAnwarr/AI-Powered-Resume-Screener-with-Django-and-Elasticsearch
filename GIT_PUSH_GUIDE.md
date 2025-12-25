# Push Your Project to GitHub - Step by Step

## Prerequisites
- Git installed (`git --version` to verify)
- GitHub account created
- Repository created on GitHub (empty, no README)

---

## STEP-BY-STEP GUIDE

### Step 1️⃣: Open Terminal in Your Project Folder

**Windows (Option A - Command Prompt):**
```
cd c:\AI-Powered_Resume_Screener_with_Django_and_Elasticsearch\resume_screener
```

**Windows (Option B - PowerShell):**
```powershell
cd 'c:\AI-Powered_Resume_Screener_with_Django_and_Elasticsearch\resume_screener'
```

---

### Step 2️⃣: Initialize Git Repository

```bash
git init
```

✓ This creates a `.git` folder (hidden)

---

### Step 3️⃣: Configure Git (First Time Only)

**Global configuration (recommended):**
```bash
git config --global user.name "Your Full Name"
git config --global user.email "your.email@example.com"
```

**Or just for this project:**
```bash
git config user.name "Your Full Name"
git config user.email "your.email@example.com"
```

---

### Step 4️⃣: Add All Files

```bash
git add .
```

✓ This stages all files for commit

---

### Step 5️⃣: Verify Staged Files (Optional but Recommended)

```bash
git status
```

Expected output:
```
On branch master
Initial commit
Changes to be committed:
  new file:   .env.example
  new file:   .gitignore
  new file:   README.md
  new file:   QUICKSTART.md
  ...
  
Untracked files: (should be empty or only show node_modules, venv, etc.)
```

**If you see unwanted files:**
```bash
git reset <filename>      # Remove specific file
git reset                 # Remove all
```

---

### Step 6️⃣: Create Initial Commit

```bash
git commit -m "Initial commit: AI-Powered Resume Screener with Django and Elasticsearch"
```

✓ This creates a snapshot of your code

---

### Step 7️⃣: Add Remote Repository

**First, get your GitHub repository URL:**
1. Go to https://github.com/new
2. Create new repository named `resume-screener`
3. Copy the HTTPS URL (should look like: `https://github.com/YOUR_USERNAME/resume-screener.git`)

**Then add it to git:**
```bash
git remote add origin https://github.com/YOUR_USERNAME/resume-screener.git
```

Replace `YOUR_USERNAME` with your actual GitHub username

---

### Step 8️⃣: Set Main Branch (if needed)

```bash
git branch -M main
```

✓ Renames master to main (GitHub default)

---

### Step 9️⃣: Push to GitHub

```bash
git push -u origin main
```

**What you'll see:**
```
Enumerating objects: 45, done.
Counting objects: 100% (45/45), done.
Delta compression using up to 8 threads
Compressing objects: 100% (30/30), done.
Writing objects: 100% (45/45), 156.89 KiB | 5.23 MiB/s, done.
...
* [new branch]      main -> main
Branch 'main' set up to track remote branch 'main' from 'origin'.
```

✓ Your code is now on GitHub!

---

### Step 🔟: Verify Push Success

**Option 1 - Command line:**
```bash
git log --oneline            # Shows your commits
git remote -v               # Shows remote URL
```

**Option 2 - GitHub website:**
1. Go to https://github.com/YOUR_USERNAME/resume-screener
2. You should see all your files there!

---

## COMPLETE COMMAND SUMMARY

Copy-paste all at once:

```bash
cd c:\AI-Powered_Resume_Screener_with_Django_and_Elasticsearch\resume_screener
git init
git config user.name "Your Full Name"
git config user.email "your.email@example.com"
git add .
git status
git commit -m "Initial commit: AI-Powered Resume Screener with Django and Elasticsearch"
git remote add origin https://github.com/YOUR_USERNAME/resume-screener.git
git branch -M main
git push -u origin main
```

---

## AFTER PUSHING - What Your Team Can Do

```bash
# Clone your repository
git clone https://github.com/YOUR_USERNAME/resume-screener.git
cd resume-screener

# Setup and run
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
cd backend
python manage.py download_spacy_model
cd ..
.\RUN.bat
```

---

## TROUBLESHOOTING

### Error: "fatal: not a git repository"
```bash
# Make sure you're in the right directory
cd resume_screener
# Then try again
git status
```

### Error: "remote origin already exists"
```bash
git remote remove origin
git remote add origin https://github.com/YOUR_USERNAME/resume-screener.git
```

### Error: "Permission denied (publickey)"
You need to set up SSH keys:
1. Generate SSH key: `ssh-keygen -t ed25519 -C "your.email@example.com"`
2. Add to GitHub: https://github.com/settings/keys
3. Or use HTTPS instead of SSH (easier)

### Want to use SSH instead of HTTPS?
```bash
git remote set-url origin git@github.com:YOUR_USERNAME/resume-screener.git
git push -u origin main
```

### Files in git that shouldn't be there?
```bash
git rm --cached venv/           # Remove without deleting
git commit -m "Remove venv from tracking"
git push origin main
```

---

## MAKING CHANGES LATER

After initial push, whenever you make changes:

```bash
# See what changed
git status

# Stage changes
git add .

# Commit
git commit -m "Description of changes"

# Push
git push
```

---

## GIT WORKFLOW SUMMARY

```
Local Changes → git add → git commit → git push → GitHub
     ↑                                                ↓
     └────────── git pull (others' changes) ────────┘
```

---

## USEFUL GIT COMMANDS

```bash
# See commit history
git log

# See last 5 commits
git log --oneline -5

# See what changed in latest commit
git show

# Create a new branch
git checkout -b feature/new-feature

# Switch branch
git checkout main

# See all branches
git branch -a

# Merge branch
git merge feature/new-feature

# See differences
git diff

# Undo last commit (keep changes)
git reset --soft HEAD~1

# Undo last commit (discard changes)
git reset --hard HEAD~1
```

---

## NEXT STEPS

1. ✓ Push your repository (follow steps above)
2. ✓ Share the GitHub link with your team
3. ✓ They can clone and start using it
4. ✓ Set up branch protection rules (optional)
5. ✓ Enable GitHub Pages for documentation (optional)

---

## SUPPORT

- Git documentation: https://git-scm.com/doc
- GitHub help: https://docs.github.com
- Need SSH help?: https://docs.github.com/en/authentication/connecting-to-github-with-ssh

---

**Your project is ready! 🎉**

Follow the steps above to push your AI-Powered Resume Screener to GitHub!

---

*Last Updated: December 25, 2024*
