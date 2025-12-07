# 🚀 Configure abrathorpm.com with Railway - Step by Step

## ✅ Step 1: Domain Registered
- ✅ Domain: `abrathorpm.com`
- ✅ Registrar: Google Domains

## 📋 Steps 2-6: Complete Setup

---

## Step 2: Deploy to Railway (If Not Done)

### Check if Already Deployed:

1. **Go to:** https://railway.app
2. **Check if you have a project:**
   - If you see your `pmrathore` project → Skip to Step 3
   - If not → Follow deployment steps below

### Deploy to Railway:

1. **Sign in to Railway:**
   - Go to https://railway.app
   - Click "Login"
   - Choose "Login with GitHub"
   - Authorize Railway

2. **Create New Project:**
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Select your `pmrathore` repository
   - Railway will start deploying automatically

3. **Wait for Deployment:**
   - Takes 1-2 minutes
   - Watch the build logs
   - Should show "Deployed successfully"

4. **Get Railway URL:**
   - Once deployed, Railway gives you a URL like: `your-app.railway.app`
   - **Test this URL** - does it show your Hello World page?
   - ✅ If yes → Deployment successful!

---

## Step 3: Add Domain in Railway

1. **In Railway Dashboard:**
   - Click on your project
   - Go to **"Settings"** tab (gear icon)
   - Scroll down to **"Domains"** section

2. **Add Custom Domain:**
   - Click **"Add Domain"** or **"Custom Domain"** button
   - Enter: `abrathorpm.com`
   - Click **"Add"** or **"Save"**

3. **Railway will show DNS instructions:**
   - You'll see either:
     - A **CNAME** value (e.g., `cname.railway.app`)
     - An **IP address** (A record)
   - **⚠️ COPY THIS VALUE** - you'll need it in Step 4!

4. **Also add www subdomain:**
   - Click "Add Domain" again
   - Enter: `www.abrathorpm.com`
   - Railway will give you the same DNS value

---

## Step 4: Configure DNS in Google Domains

1. **Go to Google Domains:**
   - Visit: https://domains.google/
   - Sign in with your Google account
   - Click on your domain: `abrathorpm.com`

2. **Open DNS Settings:**
   - Click **"DNS"** in the left sidebar
   - Scroll to **"Custom resource records"** section

3. **Add DNS Record:**

   **If Railway gave you a CNAME:**
   
   a. **For root domain (@):**
   - Click **"Add record"** or the **"+"** button
   - **Name:** `@` (or leave blank - depends on Google Domains interface)
   - **Type:** `CNAME`
   - **Data/Value:** [Paste Railway's CNAME value]
   - **TTL:** `3600` (or leave default)
   - Click **"Save"** or **"Add"**

   b. **For www subdomain:**
   - Click **"Add record"** again
   - **Name:** `www`
   - **Type:** `CNAME`
   - **Data/Value:** [Same Railway CNAME value]
   - **TTL:** `3600`
   - Click **"Save"**

   **If Railway gave you an IP address (A record):**
   
   a. **For root domain:**
   - **Name:** `@` (or leave blank)
   - **Type:** `A`
   - **Data/Value:** [Railway's IP address]
   - **TTL:** `3600`
   - Click **"Save"**

   b. **For www:**
   - **Name:** `www`
   - **Type:** `A`
   - **Data/Value:** [Same IP address]
   - **TTL:** `3600`
   - Click **"Save"**

4. **Verify records are saved:**
   - You should see both records in the list
   - `@` (or blank) → CNAME → Railway value
   - `www` → CNAME → Railway value

---

## Step 5: Wait for DNS Propagation

1. **Time required:**
   - Usually: **15-30 minutes**
   - Can take up to: **48 hours** (rare)
   - Most common: **20-30 minutes**

2. **Check DNS status:**
   - Visit: https://www.whatsmydns.net/#CNAME/abrathorpm.com
   - Or: https://dnschecker.org/
   - Enter: `abrathorpm.com`
   - Check if DNS is propagating worldwide

3. **Check in Railway:**
   - Go to Railway → Settings → Domains
   - `abrathorpm.com` should show as "Active" or "Verified" once DNS is ready
   - Railway will automatically provision SSL/HTTPS

---

## Step 6: Verify Everything Works

1. **Test your domain:**
   - Open browser
   - Visit: `https://abrathorpm.com`
   - You should see your Hello World page!

2. **Test www subdomain:**
   - Visit: `https://www.abrathorpm.com`
   - Should also work

3. **Check SSL:**
   - The URL should show a padlock (🔒)
   - Railway provides SSL automatically

---

## ✅ Final Checklist

- [ ] Railway app deployed and running
- [ ] Railway URL works (test it!)
- [ ] Domain `abrathorpm.com` added in Railway Settings → Domains
- [ ] Domain `www.abrathorpm.com` added in Railway
- [ ] DNS records added in Google Domains
- [ ] DNS records saved/verified
- [ ] Waited 15-30 minutes for propagation
- [ ] Checked DNS propagation status
- [ ] Railway shows domain as active
- [ ] `https://abrathorpm.com` works!
- [ ] `https://www.abrathorpm.com` works!

---

## 🆘 Troubleshooting

### "Domain not found" after 1 hour
- Double-check DNS records are correct
- Verify they're saved in Google Domains
- Check Railway shows domain as added
- Wait longer (can take up to 48 hours)

### Railway shows "Pending" for domain
- DNS hasn't propagated yet
- Wait 15-30 more minutes
- Check DNS propagation status

### SSL not working
- Wait for DNS to fully propagate
- Railway adds SSL automatically once DNS is ready
- Can take a few minutes after DNS is ready

### www subdomain not working
- Make sure you added `www` record in Google Domains
- Verify it points to the same Railway value
- Wait for DNS propagation

---

## 📞 Quick Reference

- **Google Domains:** https://domains.google/
- **Railway:** https://railway.app
- **DNS Checker:** https://www.whatsmydns.net/#CNAME/abrathorpm.com
- **Your Domain:** https://abrathorpm.com (once DNS propagates)

---

**Ready to start?** Let's begin with Step 2 - checking Railway deployment!

