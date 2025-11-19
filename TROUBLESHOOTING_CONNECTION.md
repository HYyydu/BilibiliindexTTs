# Troubleshooting: Can't Connect to Cloud Instance

## 🐛 Problem: Connection Timeout

**Error:** `ERR_CONNECTION_TIMED_OUT` when trying to access instance

**Common Causes:**
- School/Corporate WiFi blocking connections
- Firewall blocking ports
- Instance not fully started
- Wrong connection method

---

## ✅ Solutions (Try in Order)

### Solution 1: Use Vast.ai Built-in Terminal ⭐ **BEST FOR SCHOOL WiFi**

**Steps:**
1. Go to Vast.ai dashboard
2. Click on your instance
3. Look for one of these:
   - **"Terminal"** button/icon
   - **"Console"** tab
   - **"Web Terminal"** link
   - **"SSH"** button (opens web terminal)

**Why this works:**
- ✅ No external connection needed
- ✅ Works through Vast.ai's servers
- ✅ School WiFi can't block it
- ✅ Same functionality as SSH

---

### Solution 2: Use SSH from Terminal (If Allowed)

**Steps:**
1. **In Vast.ai**, find SSH connection details:
   - Look for "SSH" section on instance page
   - Copy the SSH command (looks like):
     ```bash
     ssh root@47.186.63.142 -p 12345
     ```

2. **On your Mac**, open Terminal:
   ```bash
   # Paste the SSH command from Vast.ai
   ssh root@47.186.63.142 -p YOUR_PORT
   ```

3. **If it works:** You're connected! ✅
4. **If blocked:** Try Solution 1 or 3

---

### Solution 3: Use Mobile Hotspot

**If school WiFi blocks everything:**

1. **Enable hotspot** on your phone
2. **Connect Mac** to phone's hotspot
3. **Try connecting** again (SSH or browser)
4. **Usually works** because mobile networks don't block cloud connections

---

### Solution 4: Check Instance Status

**Make sure instance is fully started:**

1. **In Vast.ai**, check instance status
2. **Wait 2-5 minutes** after launch
3. **Look for:** "Status: success, running"
4. **If still starting:** Wait a bit longer

---

### Solution 5: Use Different Port/URL

**Jupyter might be on different port:**

1. **In Vast.ai**, look for connection details
2. **Check for:** Jupyter URL (might be different port)
3. **Try:** The URL provided by Vast.ai (not just IP)

**Example:**
- ❌ Wrong: `http://47.186.63.142` (default port 80)
- ✅ Right: `http://47.186.63.142:8888` (Jupyter port)
- ✅ Right: Use URL from Vast.ai dashboard

---

## 🎯 Recommended: Use Vast.ai Web Terminal

**This is the easiest solution for school WiFi:**

1. **Go to:** Vast.ai dashboard
2. **Click:** Your instance
3. **Look for:** "Terminal", "Console", or "SSH" button
4. **Click it:** Opens web-based terminal
5. **You're in!** ✅

**This works because:**
- Connection goes through Vast.ai's servers
- School WiFi sees it as regular web traffic
- No blocked ports or IPs

---

## 📋 What to Do Once Connected

**Once you're connected (via any method):**

1. **Verify you're in:**
   ```bash
   pwd  # Should show /root or similar
   nvidia-smi  # Should show RTX 4090
   ```

2. **Continue with setup:**
   - Follow Step 5 onwards in `CLOUD_SETUP_GUIDE.md`
   - Upload your code
   - Install dependencies
   - Start API server

---

## 🔍 How to Find Connection Info in Vast.ai

**In Vast.ai dashboard:**

1. **Click:** Your instance card
2. **Look for:**
   - "Connection" section
   - "SSH" details
   - "Terminal" button
   - "Console" tab
   - Connection string/command

3. **Common locations:**
   - Top of instance details page
   - Sidebar on instance page
   - "Actions" menu (three dots)

---

## ✅ Quick Checklist

- [ ] Tried Vast.ai web terminal? (Best for school WiFi)
- [ ] Tried SSH from Mac Terminal?
- [ ] Tried mobile hotspot?
- [ ] Checked instance is fully started?
- [ ] Used correct port/URL from Vast.ai?

---

## 💡 Pro Tip

**For school WiFi, always use:**
- ✅ Vast.ai's built-in web terminal (easiest)
- ✅ Mobile hotspot (if web terminal not available)

**Avoid:**
- ❌ Direct browser access to IP (often blocked)
- ❌ SSH if school blocks it

---

## 🎯 Next Steps

Once connected (via any method):
1. Continue with `CLOUD_SETUP_GUIDE.md` Step 5
2. Upload your code
3. Set up API server

**The connection method doesn't matter - once you're in, everything else is the same!**

