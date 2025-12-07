# 🐍 Install Python - Quick Guide

## Method 1: Using Windows Package Manager (winget)

Open PowerShell as Administrator and run:
```powershell
winget install Python.Python.3.12
```

## Method 2: Manual Installation (Recommended)

1. **Download Python:**
   - Go to: https://www.python.org/downloads/
   - Click the big yellow "Download Python 3.x.x" button
   - The installer will download automatically

2. **Run the Installer:**
   - Double-click the downloaded file (e.g., `python-3.12.x-amd64.exe`)
   - **IMPORTANT:** Check the box "Add Python to PATH" at the bottom
   - Click "Install Now"
   - Wait for installation (takes 1-2 minutes)

3. **Verify Installation:**
   - Close and reopen PowerShell
   - Run: `python --version`
   - You should see: `Python 3.12.x`

4. **Test pip:**
   - Run: `pip --version`
   - Should show pip version

## After Installation

Once Python is installed:

1. **Restart PowerShell** (important!)
2. Navigate to your project:
   ```powershell
   cd C:\Users\abhis\abrathor-website
   ```
3. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
4. Run your website:
   ```powershell
   python app.py
   ```
5. Open browser: **http://localhost:5000**

## Troubleshooting

**"Python was not found" after installation:**
- Make sure you checked "Add Python to PATH" during installation
- Restart PowerShell completely
- Try: `py --version` instead of `python --version`

**If PATH wasn't added:**
- Reinstall Python and make sure to check "Add Python to PATH"
- Or manually add Python to PATH in System Environment Variables

