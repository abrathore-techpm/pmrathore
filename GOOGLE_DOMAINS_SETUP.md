# 🌐 Register abrathor.pm with Google Domains

## ⚠️ Important Notes

1. **Google Domains is transitioning to Squarespace:**
   - Google Domains is still operational
   - Your domain will eventually be managed by Squarespace
   - All features and DNS management will continue to work
   - No action needed from you during transition

2. **.pm Domain Eligibility:**
   - `.pm` domains typically require residency in European Economic Area (EEA) or Switzerland
   - Google Domains may check eligibility during registration
   - If you're not eligible, consider alternative TLDs (`.com`, `.net`, `.dev`, etc.)

## 📝 Step-by-Step Registration

### Step 1: Go to Google Domains

1. **Visit:** https://domains.google/
2. **Sign in** with your Google account
3. If you don't have an account, create one (free)

### Step 2: Search for Domain

1. **In the search box**, type: `abrathor.pm`
2. **Click "Search"** or press Enter
3. **Check availability:**
   - ✅ If available → Shows price and "Add to cart"
   - ❌ If taken → Shows alternatives or suggests similar names

### Step 3: Add to Cart

1. **If available**, click "Add to cart" or the shopping cart icon
2. **Review the price:**
   - Usually $15-25/year for .pm domains
   - First year may have discounts

### Step 4: Configure Domain

1. **Choose registration period:**
   - Select 1 year (minimum) or multiple years
   - Multiple years often save money

2. **Privacy Protection:**
   - Google Domains includes **free WHOIS privacy**
   - This hides your personal info from public records
   - Recommended: Keep it enabled

3. **Auto-renewal:**
   - Enable auto-renewal to avoid losing your domain
   - You can disable later if needed

### Step 5: Checkout

1. **Review your cart:**
   - Domain: `abrathor.pm`
   - Registration period
   - Total price

2. **Enter contact information:**
   - Name, address, phone, email
   - Required for domain registration (ICANN requirement)
   - Privacy protection will hide this from public

3. **Payment:**
   - Enter credit card or use Google Pay
   - Complete purchase

4. **Verify email** (if required):
   - Check your email for verification link
   - Click to verify

### Step 6: Access DNS Settings

**After purchase:**

1. **Go to:** https://domains.google/
2. **Click on your domain:** `abrathor.pm`
3. **Click "DNS"** in the left sidebar
4. You'll see DNS management options

## 🔧 Configure DNS for Railway

**After you deploy to Railway:**

### Step 1: Add Domain in Railway

1. Go to Railway → Your Project → Settings → Domains
2. Click "Add Domain"
3. Enter: `abrathor.pm`
4. Railway will show DNS instructions (CNAME or IP address)
5. **Copy the DNS value Railway provides**

### Step 2: Configure DNS in Google Domains

1. **In Google Domains:**
   - Go to your domain → DNS section
   - Scroll to "Custom resource records"

2. **Add CNAME record** (if Railway gave you a CNAME):
   - Click "Add record"
   - **Name:** `@` (or leave blank for root domain)
   - **Type:** CNAME
   - **Data:** [Railway's CNAME value]
   - **TTL:** 3600
   - Click "Add"

3. **Add www subdomain:**
   - Click "Add record" again
   - **Name:** `www`
   - **Type:** CNAME
   - **Data:** [Same Railway CNAME value]
   - **TTL:** 3600
   - Click "Add"

4. **If Railway gave you an IP address (A record):**
   - **Name:** `@`
   - **Type:** A
   - **Data:** [Railway's IP address]
   - **TTL:** 3600

5. **Save changes** (usually auto-saves)

### Step 3: Wait for DNS Propagation

- **Time:** 15-30 minutes (can take up to 48 hours)
- **Check status:** https://www.whatsmydns.net/#CNAME/abrathor.pm
- Railway will automatically add SSL/HTTPS once DNS is ready

## 💰 Pricing

- **.pm domain:** ~$15-25/year on Google Domains
- **WHOIS Privacy:** Free (included)
- **DNS Management:** Free
- **Email forwarding:** Free (optional)

## ✅ After Registration Checklist

- [ ] Domain registered successfully
- [ ] Email verified (if required)
- [ ] DNS settings accessible in Google Domains
- [ ] Railway app deployed
- [ ] Domain added in Railway Settings → Domains
- [ ] DNS records added in Google Domains
- [ ] DNS propagated (check after 15-30 min)
- [ ] Website accessible at `https://abrathor.pm`

## 🔄 Alternative: If .pm Not Available

**If `abrathor.pm` is taken or you're not eligible:**

Consider these alternatives:
- `abrathor.com` (~$12/year)
- `abrathor.net` (~$12/year)
- `abrathor.dev` (~$12-15/year)
- `abrathor.io` (~$30-40/year)
- `abrathor.tech` (~$20-30/year)

**Same process applies** - just search for the alternative domain!

## 📋 Quick Reference

**Google Domains:** https://domains.google/
**DNS Checker:** https://www.whatsmydns.net/
**Railway:** https://railway.app

## 🆘 Troubleshooting

**"Domain not eligible" error:**
- .pm domains require EEA/Switzerland residency
- Consider alternative TLDs (`.com`, `.net`, etc.)

**"Domain already taken":**
- Try variations: `abrathor-tech.pm`, `abrathor-website.pm`
- Or use different TLD

**DNS not working after 1 hour:**
- Double-check DNS records are correct
- Verify they're saved in Google Domains
- Check Railway shows domain as active

---

**Ready to register?** Go to https://domains.google/ and search for `abrathor.pm`!

