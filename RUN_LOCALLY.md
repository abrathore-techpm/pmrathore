# 🚀 How to Run Your Website Locally

## Quick Answer

**URL:** `http://localhost:5000`

Once running, open your browser and go to: **http://localhost:5000**

---

## Step-by-Step Instructions

### Step 1: Install Python (if not installed)

1. **Download Python:**
   - Go to: https://www.python.org/downloads/
   - Click "Download Python 3.x.x" (latest version)
   - Run the installer

2. **During Installation:**
   - ✅ **IMPORTANT:** Check "Add Python to PATH" at the bottom
   - Click "Install Now"
   - Wait for installation to complete

3. **Verify Installation:**
   - Close and reopen PowerShell
   - Run: `python --version`
   - You should see something like: `Python 3.11.x`

### Step 2: Install Dependencies

Open PowerShell in your project folder:

```powershell
cd C:\Users\abhis\abrathor-website
pip install -r requirements.txt
```

This will install Flask and Gunicorn.

### Step 3: Run the Website

**Option A: Easy Way (Double-click)**
- Double-click `run_local.bat` in the project folder
- It will set everything up and start the server automatically

**Option B: Manual Way (PowerShell)**
```powershell
cd C:\Users\abhis\abrathor-website
python app.py
```

### Step 4: Open in Browser

Once you see:
```
 * Running on http://0.0.0.0:5000
 * Debug mode: on
```

1. Open your web browser (Chrome, Firefox, Edge, etc.)
2. Go to: **http://localhost:5000**
3. You should see your "Hello World!" page!

---

## What You'll See

- **Terminal/PowerShell:** Shows Flask server running
- **Browser:** Shows your beautiful Hello World page with purple gradient background

---

## Stop the Server

To stop the server:
- Press `Ctrl + C` in the PowerShell window
- Or close the PowerShell window

---

## Troubleshooting

### "Python was not found"
- Install Python from python.org
- Make sure to check "Add Python to PATH" during installation
- Restart PowerShell after installation

### "pip is not recognized"
- Python might not be in PATH
- Try: `python -m pip install -r requirements.txt`
- Or reinstall Python with "Add to PATH" checked

### "Port 5000 already in use"
- Another program is using port 5000
- Close other applications
- Or change the port in `app.py` (line 54): `port=5001` instead of `port=5000`
- Then use: `http://localhost:5001`

### "ModuleNotFoundError: No module named 'flask'"
- Run: `pip install -r requirements.txt`
- Make sure you're in the correct directory

---

## Summary

1. Install Python (with PATH option)
2. Run: `pip install -r requirements.txt`
3. Run: `python app.py`
4. Open: **http://localhost:5000**

That's it! 🎉

