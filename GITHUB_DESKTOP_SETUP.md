# 🖥️ GitHub Desktop Setup - Step by Step

## Step 1: Install GitHub Desktop

1. **If not installed yet:**
   - The download page should be open: https://desktop.github.com/
   - Click "Download for Windows"
   - Run the installer
   - Follow installation wizard

2. **Open GitHub Desktop** after installation

## Step 2: Sign In to GitHub

1. **When GitHub Desktop opens:**
   - Click "Sign in to GitHub.com"
   - Or: File → Options → Accounts → Sign in

2. **Authorize GitHub Desktop:**
   - It will open your browser
   - Click "Authorize desktop" or "Authorize GitHub Desktop"
   - You'll be redirected back to GitHub Desktop

3. **You should now be signed in!**

## Step 3: Add Your Local Repository

1. **In GitHub Desktop:**
   - Click **"File"** → **"Add Local Repository"**
   - Or click the **"+"** button → **"Add"** → **"Add Existing Repository"**

2. **Browse to your project:**
   - Click **"Choose..."**
   - Navigate to: `C:\Users\abhis\abrathor-website`
   - Select the folder
   - Click **"Add repository"**

3. **GitHub Desktop will detect your repository:**
   - You should see your commits
   - Current branch: `main`
   - Files ready to push

## Step 4: Push to GitHub

1. **Check the bottom of GitHub Desktop:**
   - You should see: "This branch has no remote"
   - Or: "This branch is X commits ahead of origin/main"

2. **Click "Publish repository"** or **"Push origin"**:
   - If you see "Publish repository":
     - ✅ Check "Keep this code private" if you want (or leave unchecked for public)
     - Click **"Publish repository"**
   - If you see "Push origin":
     - Just click **"Push origin"**

3. **Wait for push to complete:**
   - You'll see progress in the bottom status bar
   - Should take a few seconds

## Step 5: Verify on GitHub

1. **Check your repository:**
   - Visit: https://github.com/abrathore-techpm/pmrathore
   - You should now see all your files!

2. **Files you should see:**
   - ✅ `app.py`
   - ✅ `requirements.txt`
   - ✅ `Procfile`
   - ✅ `.gitignore`
   - ✅ `README.md`
   - ✅ Other guide files

## ✅ Success!

Once files are on GitHub, you can proceed to Railway deployment!

---

## 🆘 Troubleshooting

### "Repository not found"
- Make sure you're signed in with the correct GitHub account
- Verify the repository exists: https://github.com/abrathore-techpm/pmrathore

### "Authentication failed"
- Sign out and sign back in
- Check your internet connection
- Try File → Options → Accounts → Sign out, then sign in again

### "Nothing to commit"
- Your files are already committed (that's fine!)
- Just click "Push origin" or "Publish repository"

### Can't find the repository folder
- Make sure you're browsing to: `C:\Users\abhis\abrathor-website`
- The folder should contain `app.py` and other files

---

## 🚀 Next Steps After Push

Once files are on GitHub:

1. **Go to Railway:** https://railway.app
2. **New Project** → **Deploy from GitHub repo**
3. **Select:** `pmrathore` repository
4. **Railway will deploy automatically!**

Then follow the DNS configuration steps for `abrathorpm.com`.

---

**Ready?** Install GitHub Desktop and follow the steps above!

