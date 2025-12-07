# 🚂 Quick Start: Deploy to Railway

## Step-by-Step (5 minutes)

### 1. Install Git (if not installed)
- Download from: https://git-scm.com/download/win
- During installation, use default options
- Restart PowerShell after installation

### 2. Create GitHub Repository
1. Go to https://github.com and sign in
2. Click the **+** icon → **New repository**
3. Name it: `abrathor-website`
4. Make it **Public** (or Private, both work)
5. **DO NOT** check "Add a README" (you already have one)
6. Click **Create repository**
7. **Copy the repository URL** (you'll need it in step 3)

### 3. Push Code to GitHub

Open PowerShell in the project folder and run:

```powershell
# Navigate to project
cd C:\Users\abhis\abrathor-website

# Initialize git (if not done)
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit - Hello World website"

# Add GitHub remote (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/abrathor-website.git

# Rename branch to main
git branch -M main

# Push to GitHub
git push -u origin main
```

**Note:** If you get authentication errors, GitHub may ask you to use a Personal Access Token instead of password.

### 4. Deploy to Railway

1. **Go to Railway**: https://railway.app
2. **Sign up/Login** with GitHub (click "Login with GitHub")
3. **Create New Project**:
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Authorize Railway if prompted
   - Select your `abrathor-website` repository
4. **Wait for deployment** (takes 1-2 minutes)
   - Railway will automatically:
     - Detect Python
     - Install dependencies from `requirements.txt`
     - Start the app using `Procfile`
5. **Get your Railway URL**:
   - Click on your project
   - Go to "Settings" → "Domains"
   - You'll see a Railway URL like: `your-app.railway.app`
   - Click it to test your site!

### 5. Add Your Domain (abrathor.pm)

1. **In Railway**:
   - Go to your project → "Settings" → "Domains"
   - Click "Add Domain"
   - Enter: `abrathor.pm`
   - Railway will show you DNS instructions

2. **At Your Domain Registrar**:
   - Log into where you bought `abrathor.pm`
   - Go to DNS settings
   - Add a **CNAME record**:
     - **Name**: `@` (or leave blank)
     - **Value**: The CNAME Railway provides (e.g., `cname.railway.app`)
   - Also add for `www`:
     - **Name**: `www`
     - **Value**: Same CNAME value

3. **Wait 15-30 minutes** for DNS to propagate
   - Railway will automatically add SSL/HTTPS once DNS is ready
   - Check status: https://www.whatsmydns.net/#CNAME/abrathor.pm

### 6. Done! 🎉

Visit `https://abrathor.pm` and see your Hello World site!

## Troubleshooting

**Git not found?**
- Install from: https://git-scm.com/download/win
- Restart PowerShell after installation

**GitHub authentication error?**
- Use a Personal Access Token instead of password
- Create one: GitHub → Settings → Developer settings → Personal access tokens

**Railway build fails?**
- Check the build logs in Railway dashboard
- Make sure `requirements.txt` and `Procfile` are correct

**Domain not working?**
- Wait longer for DNS (can take up to 48 hours)
- Double-check DNS records match Railway's instructions
- Verify domain is added in Railway settings

## Future Updates

To update your site:
```powershell
git add .
git commit -m "Update message"
git push
```
Railway will automatically redeploy!

