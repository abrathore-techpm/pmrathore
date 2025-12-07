# 🚀 Deploy to Railway - Right Now!

## ✅ What's Already Done

- ✅ Git installed
- ✅ Git repository initialized
- ✅ All files committed
- ✅ Ready to push to GitHub

## Step 1: Create GitHub Repository (2 minutes)

1. **GitHub should be open in your browser** (if not, go to: https://github.com/new)

2. **Fill in the form:**
   - **Repository name:** `abrathor-website` (or any name you like)
   - **Description:** (optional) "Hello World website for abrathor.pm"
   - **Visibility:** Choose Public or Private (both work)
   - **⚠️ IMPORTANT:** Do NOT check "Add a README file" (you already have one)
   - **Do NOT** add .gitignore or license (you already have .gitignore)

3. **Click "Create repository"**

4. **Copy the repository URL** from the next page
   - It will look like: `https://github.com/YOUR_USERNAME/abrathor-website.git`
   - Or: `git@github.com:YOUR_USERNAME/abrathor-website.git`

## Step 2: Push Code to GitHub

After creating the repository, GitHub will show you commands. But here's what to run:

**Open PowerShell in your project folder and run:**

```powershell
cd C:\Users\abhis\abrathor-website

# Replace YOUR_USERNAME with your actual GitHub username
git remote add origin https://github.com/YOUR_USERNAME/abrathor-website.git

git branch -M main

git push -u origin main
```

**Note:** If you get authentication errors:
- GitHub may ask for a Personal Access Token instead of password
- Create one: GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
- Generate new token with "repo" permissions
- Use the token as your password when pushing

## Step 3: Deploy to Railway (3 minutes)

1. **Go to Railway:** https://railway.app

2. **Sign up/Login:**
   - Click "Login"
   - Choose "Login with GitHub"
   - Authorize Railway to access your GitHub

3. **Create New Project:**
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Select your `abrathor-website` repository

4. **Wait for Deployment:**
   - Railway will automatically:
     - Detect Python
     - Install dependencies
     - Start your app
   - Takes 1-2 minutes
   - Watch the build logs!

5. **Get Your Railway URL:**
   - Once deployed, click on your project
   - Go to "Settings" → "Domains"
   - You'll see a Railway URL like: `your-app.railway.app`
   - Click it to test!

## Step 4: Add Your Domain (abrathor.pm)

1. **In Railway Dashboard:**
   - Go to your project → "Settings" → "Domains"
   - Click "Add Domain"
   - Enter: `abrathor.pm`
   - Railway will show DNS instructions

2. **At Your Domain Registrar:**
   - Log into where you bought `abrathor.pm`
   - Go to DNS settings
   - Add a **CNAME record:**
     - **Name/Host:** `@` (or leave blank)
     - **Value/Target:** The CNAME Railway provides
     - **TTL:** 3600 (or default)
   - **Also add for www:**
     - **Name/Host:** `www`
     - **Value/Target:** Same CNAME value

3. **Wait 15-30 minutes** for DNS propagation
   - Railway will automatically add SSL/HTTPS
   - Check status: https://www.whatsmydns.net/#CNAME/abrathor.pm

## Step 5: Done! 🎉

Visit **https://abrathor.pm** and see your live website!

## Quick Command Reference

```powershell
# After creating GitHub repo, run these:
cd C:\Users\abhis\abrathor-website
git remote add origin https://github.com/YOUR_USERNAME/abrathor-website.git
git branch -M main
git push -u origin main
```

## Troubleshooting

**Git push authentication error?**
- Use Personal Access Token instead of password
- GitHub → Settings → Developer settings → Personal access tokens

**Railway build fails?**
- Check build logs in Railway dashboard
- Make sure `requirements.txt` and `Procfile` are correct

**Domain not working?**
- Wait longer for DNS (can take up to 48 hours)
- Verify DNS records match Railway's instructions

