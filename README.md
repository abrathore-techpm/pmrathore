# Hello World Website - abrathor.pm

A simple Python Flask web application for your first website.

## 🚀 Quick Start (Windows)

**Easiest way:**
1. Double-click `run_local.bat` - it will set everything up automatically!

**Manual way:**
1. Install dependencies:
```powershell
pip install -r requirements.txt
```

2. Run the application:
```powershell
python app.py
```

3. Open your browser and visit: `http://localhost:5000`

## 📖 Full Deployment Guide

See **[DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md)** for detailed step-by-step instructions on deploying to:
- PythonAnywhere (recommended for beginners)
- Railway
- Render
- VPS (DigitalOcean, AWS, etc.)

## Deployment Options

### Option 1: PythonAnywhere (Recommended for beginners)

1. Sign up at [pythonanywhere.com](https://www.pythonanywhere.com) (free tier available)
2. Upload your files (`app.py` and `requirements.txt`)
3. In the Web tab, create a new web app
4. Point it to your `app.py` file
5. Configure your domain `abrathor.pm` in the Web tab
6. Update DNS records at your domain registrar to point to PythonAnywhere

### Option 2: Heroku

1. Install Heroku CLI
2. Create a `Procfile` with: `web: gunicorn app:app`
3. Run:
```bash
heroku create
git push heroku main
heroku open
```

### Option 3: VPS (DigitalOcean, AWS, etc.)

1. Set up a VPS server
2. Install Python and pip
3. Install dependencies: `pip install -r requirements.txt`
4. Use a process manager like systemd or supervisor
5. Set up Nginx as a reverse proxy
6. Configure SSL with Let's Encrypt

### Option 4: Railway or Render

1. Sign up at [railway.app](https://railway.app) or [render.com](https://render.com)
2. Connect your Git repository
3. Deploy automatically

## Domain Configuration

To use your domain `abrathor.pm`:

1. Purchase/configure the domain at a registrar (Namecheap, GoDaddy, etc.)
2. Update DNS records to point to your hosting provider
3. Configure the domain in your hosting platform's settings

## Production Considerations

For production, you should:
- Use a production WSGI server like Gunicorn
- Set `debug=False` in your Flask app
- Use environment variables for configuration
- Set up SSL/HTTPS certificates

