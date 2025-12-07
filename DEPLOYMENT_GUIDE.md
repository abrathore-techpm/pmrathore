# Step-by-Step Deployment Guide for abrathor.pm

## Prerequisites

1. **Python Installation** (if not already installed):
   - Download from [python.org](https://www.python.org/downloads/)
   - During installation, check "Add Python to PATH"
   - Verify: Open PowerShell and run `python --version` or `py --version`

2. **Domain Setup**:
   - Ensure you own `abrathor.pm` or purchase it from a registrar
   - Have access to DNS settings

## Step 1: Test Locally

1. Open PowerShell in the project directory:
   ```powershell
   cd C:\Users\abhis\abrathor-website
   ```

2. Create a virtual environment (recommended):
   ```powershell
   py -m venv venv
   venv\Scripts\activate
   ```

3. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```

4. Run the app:
   ```powershell
   python app.py
   ```

5. Open browser to `http://localhost:5000` - you should see "Hello World!"

## Step 2: Choose Your Deployment Platform

### 🟢 EASIEST: PythonAnywhere (Free tier available)

**Step-by-step:**

1. **Sign up**: Go to [pythonanywhere.com](https://www.pythonanywhere.com) and create a free account

2. **Upload files**:
   - Go to "Files" tab
   - Navigate to `mysite/` folder
   - Upload `app.py` and `requirements.txt`

3. **Install packages**:
   - Go to "Consoles" tab
   - Open a Bash console
   - Run: `pip3.10 install --user -r requirements.txt`

4. **Create web app**:
   - Go to "Web" tab
   - Click "Add a new web app"
   - Choose Flask
   - Python version: 3.10
   - Path: `/home/yourusername/mysite/app.py`

5. **Configure domain**:
   - In "Web" tab, scroll to "Static files" section
   - Add your domain `abrathor.pm` in "Domains" section
   - Note the IP address shown (you'll need this for DNS)

6. **Update DNS** (at your domain registrar):
   - Add an A record: `@` → PythonAnywhere IP address
   - Or CNAME: `@` → `yourusername.pythonanywhere.com`
   - Wait 24-48 hours for DNS propagation

7. **Reload web app**: Click the green "Reload" button in Web tab

---

### 🟡 ALTERNATIVE: Railway (Modern, Easy)

1. **Sign up**: [railway.app](https://railway.app) (GitHub login)

2. **Create new project**:
   - Click "New Project"
   - Select "Deploy from GitHub repo" (you'll need to push code to GitHub first)
   - Or use "Empty Project" and upload files

3. **Configure**:
   - Railway auto-detects Python
   - Add start command: `gunicorn app:app --bind 0.0.0.0:$PORT`
   - Or it will use the Procfile automatically

4. **Add domain**:
   - Go to Settings → Domains
   - Add custom domain: `abrathor.pm`
   - Update DNS with the provided CNAME record

5. **Deploy**: Railway auto-deploys on git push

---

### 🟡 ALTERNATIVE: Render (Free tier)

1. **Sign up**: [render.com](https://render.com)

2. **New Web Service**:
   - Connect GitHub repo or upload files
   - Build command: `pip install -r requirements.txt`
   - Start command: `gunicorn app:app`

3. **Add domain**:
   - Settings → Custom Domains
   - Add `abrathor.pm`
   - Update DNS with provided records

---

### 🔴 ADVANCED: VPS (DigitalOcean, AWS, etc.)

1. **Set up server** (Ubuntu recommended)
2. **SSH into server**
3. **Install Python**:
   ```bash
   sudo apt update
   sudo apt install python3 python3-pip nginx
   ```
4. **Upload files** (use SCP or Git)
5. **Install dependencies**:
   ```bash
   pip3 install -r requirements.txt gunicorn
   ```
6. **Create systemd service** (see `systemd-service.txt` in project)
7. **Configure Nginx** (see `nginx-config.txt` in project)
8. **Set up SSL**:
   ```bash
   sudo apt install certbot python3-certbot-nginx
   sudo certbot --nginx -d abrathor.pm
   ```

## Step 3: DNS Configuration

At your domain registrar (where you bought abrathor.pm):

### For PythonAnywhere:
- **A Record**: `@` → `IP address from PythonAnywhere`
- **CNAME**: `www` → `yourusername.pythonanywhere.com`

### For Railway/Render:
- **CNAME**: `@` → `provided-hostname.railway.app` (or render.com)
- **CNAME**: `www` → `provided-hostname.railway.app`

**DNS Propagation**: Can take 24-48 hours. Check with: `nslookup abrathor.pm`

## Step 4: Verify Deployment

1. Wait for DNS propagation (check with [whatsmydns.net](https://www.whatsmydns.net))
2. Visit `http://abrathor.pm` (or `https://` if SSL is configured)
3. You should see your Hello World page!

## Troubleshooting

- **502 Bad Gateway**: App not running, check logs
- **Domain not working**: DNS not propagated yet, wait longer
- **Import errors**: Make sure all packages in requirements.txt are installed
- **Port issues**: Check platform-specific port configuration

## Next Steps

- Customize the design in `app.py`
- Add more routes/pages
- Set up SSL/HTTPS (most platforms do this automatically)
- Add a database if needed
- Set up CI/CD for automatic deployments

