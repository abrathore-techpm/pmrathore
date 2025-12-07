# Railway Deployment Guide for abrathor.pm

## Prerequisites

1. **GitHub Account** - You'll need to push your code to GitHub
2. **Railway Account** - Sign up at [railway.app](https://railway.app) (free tier available)
3. **Domain Access** - Make sure you own `abrathor.pm` and can access DNS settings

## Step 1: Prepare Your Code for Git

1. **Initialize Git repository** (if not already done):
   ```powershell
   cd C:\Users\abhis\abrathor-website
   git init
   git add .
   git commit -m "Initial commit - Hello World website"
   ```

2. **Create GitHub repository**:
   - Go to [github.com](https://github.com) and create a new repository
   - Name it something like `abrathor-website` or `abrathor-pm`
   - **Don't** initialize with README (you already have one)
   - Copy the repository URL (e.g., `https://github.com/yourusername/abrathor-website.git`)

3. **Push to GitHub**:
   ```powershell
   git remote add origin https://github.com/yourusername/abrathor-website.git
   git branch -M main
   git push -u origin main
   ```

## Step 2: Deploy to Railway

1. **Sign up/Login to Railway**:
   - Go to [railway.app](https://railway.app)
   - Click "Login" and sign in with GitHub (recommended)

2. **Create New Project**:
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Authorize Railway to access your GitHub if prompted
   - Select your `abrathor-website` repository

3. **Configure Deployment**:
   - Railway will automatically detect it's a Python project
   - It will use your `Procfile` automatically
   - The build command will be: `pip install -r requirements.txt`
   - The start command will be: `gunicorn app:app` (from Procfile)

4. **Wait for Deployment**:
   - Railway will automatically build and deploy your app
   - You'll see build logs in real-time
   - Once deployed, you'll get a Railway URL (e.g., `your-app.railway.app`)

## Step 3: Add Custom Domain (abrathor.pm)

1. **In Railway Dashboard**:
   - Click on your project
   - Go to "Settings" tab
   - Scroll to "Domains" section
   - Click "Add Domain"

2. **Add Your Domain**:
   - Enter: `abrathor.pm`
   - Railway will provide you with DNS records

3. **Configure DNS at Your Registrar**:
   - Go to your domain registrar (where you bought abrathor.pm)
   - Find DNS settings
   - Add a **CNAME record**:
     - **Name/Host**: `@` (or leave blank, depends on registrar)
     - **Value/Target**: The CNAME value Railway provides (e.g., `your-app.railway.app`)
     - **TTL**: 3600 (or default)
   - **Also add for www**:
     - **Name/Host**: `www`
     - **Value/Target**: Same Railway CNAME value

4. **Wait for DNS Propagation**:
   - Can take 5 minutes to 48 hours (usually 15-30 minutes)
   - Check status: [whatsmydns.net](https://www.whatsmydns.net/#CNAME/abrathor.pm)
   - Railway will automatically provision SSL certificate once DNS is configured

## Step 4: Verify Deployment

1. **Check Railway Dashboard**:
   - Your app should show as "Active"
   - Check "Deployments" tab for build status
   - Check "Metrics" tab for logs

2. **Test Your Domain**:
   - Visit `https://abrathor.pm` (Railway provides SSL automatically!)
   - You should see your Hello World page

## Step 5: Future Updates

Every time you push to GitHub, Railway will automatically redeploy:

```powershell
git add .
git commit -m "Your update message"
git push
```

Railway will detect the push and redeploy automatically!

## Troubleshooting

### Build Fails
- Check build logs in Railway dashboard
- Ensure `requirements.txt` is correct
- Make sure `Procfile` exists and is correct

### Domain Not Working
- Verify DNS records are correct
- Wait longer for DNS propagation
- Check Railway logs for errors
- Ensure domain is added in Railway settings

### App Crashes
- Check "Logs" tab in Railway
- Verify `gunicorn` is in `requirements.txt`
- Check that `app.py` has the correct Flask app variable name

### Port Issues
- Railway automatically sets `$PORT` environment variable
- Gunicorn should bind to `0.0.0.0:$PORT`
- Your Procfile already handles this correctly

## Railway Free Tier Limits

- **$5 credit per month** (usually enough for small sites)
- **500 hours of usage** (shared across projects)
- **Custom domains** are free
- **SSL certificates** are automatic and free

## Cost Monitoring

- Railway shows usage in dashboard
- Set up billing alerts if needed
- For a simple Hello World site, you'll likely stay within free tier

## Next Steps

- Customize your website design
- Add more routes/pages
- Set up environment variables in Railway (Settings → Variables)
- Add a database if needed (Railway has easy database add-ons)

