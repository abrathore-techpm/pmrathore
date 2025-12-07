# 🚂 Deploy to Railway - Final Steps

## ✅ What's Done

- ✅ Code pushed to GitHub: https://github.com/abrathore-techpm/pmrathore
- ✅ Railway website opened in your browser

## Step 1: Sign in to Railway

1. **In the Railway page that opened:**
   - Click "Login" or "Start a New Project"
   - Choose "Login with GitHub"
   - Authorize Railway to access your GitHub account

## Step 2: Create New Project

1. **Click "New Project"** (big button)

2. **Select "Deploy from GitHub repo"**

3. **Authorize Railway** (if prompted):
   - Click "Configure GitHub App" or "Authorize"
   - Select repositories (you can choose "All repositories" or just `pmrathore`)
   - Click "Install" or "Authorize"

4. **Select Your Repository:**
   - Find and click on `pmrathore` repository
   - Railway will start deploying automatically!

## Step 3: Wait for Deployment

- Railway will automatically:
  - ✅ Detect it's a Python project
  - ✅ Install dependencies from `requirements.txt`
  - ✅ Start the app using `Procfile` (gunicorn app:app)
  - Takes 1-2 minutes
  - Watch the build logs in real-time!

## Step 4: Get Your Railway URL

1. **Once deployment completes:**
   - Click on your project
   - Go to "Settings" tab
   - Scroll to "Domains" section
   - You'll see a Railway URL like: `your-app.railway.app`

2. **Test it:**
   - Click the Railway URL
   - You should see your Hello World page!

## Step 5: Add Your Domain (abrathor.pm)

1. **In Railway Dashboard:**
   - Still in "Settings" → "Domains"
   - Click "Add Domain" or "Custom Domain"
   - Enter: `abrathor.pm`
   - Click "Add"

2. **Railway will show DNS instructions:**
   - It will give you a CNAME value
   - Something like: `cname.railway.app` or an IP address

3. **Update DNS at Your Domain Registrar:**
   - Log into where you bought `abrathor.pm`
   - Go to DNS settings
   - Add a **CNAME record:**
     - **Name/Host:** `@` (or leave blank, depends on registrar)
     - **Value/Target:** The CNAME Railway provides
     - **TTL:** 3600 (or default)
   - **Also add for www:**
     - **Name/Host:** `www`
     - **Value/Target:** Same CNAME value

4. **Wait for DNS Propagation:**
   - Usually 15-30 minutes (can take up to 48 hours)
   - Railway will automatically provision SSL/HTTPS once DNS is ready
   - Check status: https://www.whatsmydns.net/#CNAME/abrathor.pm

## Step 6: Done! 🎉

Visit **https://abrathor.pm** and see your live website!

## Troubleshooting

**Railway build fails?**
- Check build logs in Railway dashboard
- Make sure `requirements.txt` and `Procfile` are correct
- Verify all files were pushed to GitHub

**Domain not working?**
- Wait longer for DNS propagation (can take up to 48 hours)
- Verify DNS records match Railway's instructions exactly
- Check Railway logs for any errors

**App crashes?**
- Check "Logs" tab in Railway
- Verify `gunicorn` is in `requirements.txt` (it is!)
- Make sure `app.py` has the Flask app variable (it does!)

## Future Updates

To update your website:
```powershell
cd C:\Users\abhis\abrathor-website
git add .
git commit -m "Your update message"
git push
```
Railway will automatically redeploy on every push!

## Railway Free Tier

- **$5 credit per month** (usually enough for small sites)
- **500 hours of usage** (shared across projects)
- **Custom domains** are free
- **SSL certificates** are automatic and free

Your website will be live at **https://abrathor.pm** once DNS propagates!

