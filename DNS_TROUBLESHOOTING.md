# 🔧 DNS Troubleshooting - DNS_PROBE_FINISHED_NXDOMAIN

## What This Error Means

`DNS_PROBE_FINISHED_NXDOMAIN` means your domain `abrathor.pm` is not pointing to any server yet, or DNS hasn't been configured.

## Step-by-Step Fix

### Step 1: Verify Railway Deployment

**First, make sure your app is deployed on Railway:**

1. Go to https://railway.app
2. Check if your project is deployed and running
3. Get your Railway URL (e.g., `your-app.railway.app`)
4. **Test the Railway URL first** - does it work?
   - If Railway URL works → DNS issue
   - If Railway URL doesn't work → Deployment issue

### Step 2: Add Domain in Railway

1. **In Railway Dashboard:**
   - Go to your project
   - Click "Settings" tab
   - Scroll to "Domains" section
   - Click "Add Domain" or "Custom Domain"
   - Enter: `abrathor.pm`
   - Click "Add"

2. **Railway will show you DNS instructions:**
   - It might show a CNAME record
   - Or an A record (IP address)
   - **Copy this information** - you'll need it!

### Step 3: Configure DNS at Your Domain Registrar

**You need to update DNS where you bought `abrathor.pm`:**

1. **Log into your domain registrar** (where you bought abrathor.pm)
   - Common registrars: Namecheap, GoDaddy, Google Domains, Cloudflare, etc.

2. **Find DNS Settings:**
   - Look for "DNS Management", "DNS Settings", "Name Servers", or "DNS Records"
   - This is usually in your domain's control panel

3. **Add the DNS Record Railway Provided:**

   **If Railway gave you a CNAME:**
   - Add a **CNAME record:**
     - **Name/Host:** `@` (or leave blank, or `abrathor.pm`)
     - **Type:** CNAME
     - **Value/Target:** The CNAME Railway provided (e.g., `cname.railway.app`)
     - **TTL:** 3600 (or default)
   
   **If Railway gave you an IP address (A record):**
   - Add an **A record:**
     - **Name/Host:** `@` (or leave blank)
     - **Type:** A
     - **Value:** The IP address Railway provided
     - **TTL:** 3600

4. **Also add for www subdomain:**
   - Add another record:
     - **Name/Host:** `www`
     - **Type:** Same as above (CNAME or A)
     - **Value:** Same value Railway provided
     - **TTL:** 3600

5. **Save the changes**

### Step 4: Wait for DNS Propagation

- **DNS changes take time to propagate**
- Usually: **15-30 minutes**
- Can take up to: **24-48 hours** (rare)
- Be patient!

### Step 5: Check DNS Status

**Use these tools to check if DNS is working:**

1. **What's My DNS:** https://www.whatsmydns.net/#CNAME/abrathor.pm
   - Enter your domain
   - Check if DNS is propagating worldwide

2. **DNS Checker:** https://dnschecker.org/
   - Enter your domain
   - Select record type (CNAME or A)
   - See propagation status

3. **Command Line (PowerShell):**
   ```powershell
   nslookup abrathor.pm
   ```

### Step 6: Verify in Railway

- Go back to Railway → Settings → Domains
- Check if `abrathor.pm` shows as "Active" or "Verified"
- Railway will automatically provision SSL once DNS is ready

## Common Issues & Solutions

### Issue: "Domain not found in Railway"
**Solution:** Make sure you added the domain in Railway Settings → Domains first

### Issue: "DNS records not showing up"
**Solution:** 
- Double-check you saved DNS records at your registrar
- Some registrars need you to click "Save" or "Apply"
- Wait a few minutes and check again

### Issue: "Still getting NXDOMAIN after 1 hour"
**Solution:**
- Verify DNS records are correct (typos?)
- Check if you're using the right record type (CNAME vs A)
- Contact your domain registrar support
- Try using Railway's IP address instead of CNAME (if available)

### Issue: "Railway URL works but custom domain doesn't"
**Solution:**
- This is definitely a DNS issue
- Follow Step 3 above to configure DNS
- Wait for propagation

## Quick Checklist

- [ ] App deployed on Railway (Railway URL works)
- [ ] Domain added in Railway Settings → Domains
- [ ] DNS records added at domain registrar
- [ ] DNS records saved/applied
- [ ] Waited at least 15-30 minutes
- [ ] Checked DNS propagation status
- [ ] Railway shows domain as active

## Alternative: Use Railway URL Temporarily

While waiting for DNS:
- Use your Railway URL: `your-app.railway.app`
- This works immediately
- Once DNS propagates, `abrathor.pm` will work

## Need More Help?

1. **Check Railway Logs:** Railway Dashboard → Your Project → Logs
2. **Check Railway Status:** https://status.railway.app
3. **Railway Support:** Check Railway documentation or support

## Expected Timeline

- **Railway deployment:** 1-2 minutes ✅
- **Add domain in Railway:** 1 minute ✅
- **Configure DNS at registrar:** 5 minutes ✅
- **DNS propagation:** 15-30 minutes (sometimes up to 48 hours) ⏳
- **SSL certificate:** Automatic once DNS is ready ✅

**Total time:** Usually 20-35 minutes from start to finish!

