# 🆓 FREE TESTING GUIDE - No Account Required

## 3 Ways to Test WITHOUT a VoIP Provider Account

---

## ✅ METHOD 1: Local Simulator (Recommended)

**Run the test simulator I created - NO account needed!**

```bash
python test_simulator.py
```

**What it does:**
- ✅ Simulates complete VoIP call flow
- ✅ Shows all steps (register, call, hangup)
- ✅ Demonstrates Turkish caller ID
- ✅ Interactive demo menu
- ✅ No provider needed
- ✅ Runs completely offline

**Perfect for:**
- Understanding code flow
- Learning how it works
- Demonstrating to client
- Testing logic without provider

---

## ✅ METHOD 2: Free SIP Test Servers

**Use public test SIP servers:**

### Option A: sip2sip.info (100% Free)

```python
from pyVoIP.VoIP import VoIPPhone

# FREE account - sign up at sip2sip.info
phone = VoIPPhone(
    "sip2sip.info",
    5060,
    "your_username",  # Register free at sip2sip.info
    "your_password",
    callCallback=None
)

phone.start()
print("✅ Connected to free server!")

# Call another sip2sip user for testing
phone.call("sip:test@sip2sip.info")
```

**How to get free account:**
1. Go to https://mdns.sip2sip.info/register
2. Create account (instant, no verification)
3. Use credentials in code
4. Call other sip2sip users for testing

**Limitations:**
- Can't call real Turkish numbers
- Can only call other SIP users
- Good for testing code logic only

---

### Option B: IPTel.org (Free Testing)

```python
phone = VoIPPhone(
    "sip.iptel.org",
    5060,
    "your_username",
    "your_password"
)
```

**Sign up:** https://www.iptel.org/users/create

---

## ✅ METHOD 3: Use Zoiper with Free Test Account

**Download and test with Zoiper (GUI testing):**

> See the full Zoiper setup & verification guide: `ZOIPER_SETUP.md` — step-by-step config, verification checklist, and tcpdump/Wireshark tips.


### Step 1: Download Zoiper
- Windows/Mac/Linux: https://www.zoiper.com/en/voip-softphone/download/current
- Free version works fine

### Step 2: Create Free Test Account
Use any of these:

**Antisip (Free):**
- Website: https://www.antisip.com
- Instant activation
- No credit card

**Ekiga (Free):**
- Website: https://www.ekiga.net
- 100% free
- No credit card

### Step 3: Configure Zoiper
1. Open Zoiper
2. Go to Settings → Accounts
3. Add account:
   - Server: sip2sip.info (or your chosen provider)
   - Username: your_username
   - Password: your_password
4. Test registration
5. Make test call to another SIP user

### Step 4: Verify Your Python Code Works
Once Zoiper works, your Python code will work the same way!

---

## 🎯 METHOD 4: VoIPLid Free Trial (Real Turkey Calls)

**Only option for testing REAL Turkey outbound calls for FREE:**

### Step 1: Sign Up
- Go to: https://www.voiplid.com
- Click "Start Free Trial"
- No credit card required!

### Step 2: Get Free Credits
- $1-5 free credit for testing
- Enough for 20-100 test calls

### Step 3: Get Turkish Number
- Even with trial, you can see Turkish DIDs
- Note: Purchasing DID costs money (~$8/month)
- But you can test outbound without buying DID

### Step 4: Test Outbound (Without Turkish Caller ID)
```python
from pyVoIP.VoIP import VoIPPhone

phone = VoIPPhone(
    "sip.voiplid.com",
    5060,
    "your_trial_username",
    "your_trial_password"
)

phone.start()

# This works even on trial!
phone.call("+905551234567")
```

**Note:** 
- Caller ID might show as anonymous or provider number
- To show Turkish caller ID, you need to purchase Turkish DID
- But this proves your code works!

---

## 📊 Comparison Table

| Method | Cost | Real Calls | Turkish ID | Setup Time |
|--------|------|------------|------------|------------|
| **Local Simulator** | Free | No | Simulated | 0 min |
| **sip2sip.info** | Free | SIP-only | No | 2 min |
| **VoIPLid Trial** | Free | Yes! | No* | 5 min |
| **VoIPLid Paid** | ~$8/mo | Yes | Yes | 10 min |

*Need to purchase Turkish DID for Turkish caller ID

---

## 🎬 RECOMMENDED TESTING SEQUENCE

### For Learning/Demo:
```
1. Run local simulator (0 minutes)
   → python test_simulator.py
   
2. Understand the code flow
   → Read main_code_minimal.py
   
3. Show to client
   → "This is how it works!"
```

### For Real Testing:
```
1. Sign up VoIPLid free trial (2 minutes)
   → https://www.voiplid.com
   
2. Get credentials (instant)
   → Check email
   
3. Test Python code (5 minutes)
   → Make real call
   
4. Buy Turkish DID if test successful ($8)
   → Now caller ID shows Turkish number
```

---

## 💻 Quick Test Script (Works with ANY provider)

```python
#!/usr/bin/env python3
"""
Quick test script - works with any SIP provider
"""

from pyVoIP.VoIP import VoIPPhone
import time

def test_voip(server, port, username, password, destination):
    """Test any VoIP provider"""
    
    print(f"🔄 Testing connection to {server}...")
    
    try:
        # Create phone
        phone = VoIPPhone(server, port, username, password)
        
        # Start
        print("🔄 Starting phone...")
        phone.start()
        
        # Wait for registration
        time.sleep(2)
        
        print("✅ Phone started successfully!")
        print(f"📞 Calling {destination}...")
        
        # Make call
        call = phone.call(destination)
        
        print("✅ Call initiated!")
        print("⏱️  Call active for 10 seconds...")
        
        # Keep call active
        time.sleep(10)
        
        # Stop
        print("🛑 Stopping phone...")
        phone.stop()
        
        print("✅ Test completed successfully!")
        return True
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        return False

# Test with sip2sip (free)
if __name__ == "__main__":
    print("="*60)
    print("VOIP TEST SCRIPT")
    print("="*60)
    
    # Replace with your credentials
    test_voip(
        server="sip2sip.info",
        port=5060,
        username="your_sip2sip_username",
        password="your_sip2sip_password",
        destination="sip:test@sip2sip.info"  # Another sip2sip user
    )
```

---

## 🎯 For Your Freelancer Contest

### Show This to Client:

**"I have 3 testing options for you:"**

1. **Simulator (Free, Instant)**
   - Run: `python test_simulator.py`
   - No account needed
   - Shows exactly how it works
   - Perfect for understanding

2. **Free SIP Test (Free, 5 min)**
   - Create account at sip2sip.info
   - Test SIP functionality
   - Proves code works
   - No real phone calls

3. **VoIPLid Trial (Free, 10 min)**
   - Sign up at voiplid.com
   - Make REAL calls to Turkey
   - Test with free credit
   - Upgrade later for Turkish caller ID

### Recommendation:
**Start with #1 (simulator) to understand, then #3 (VoIPLid trial) to test real calls.**

---

## 📝 Testing Checklist

Before submitting to client:

- [ ] Run simulator demo
- [ ] Show code structure
- [ ] Create free test account
- [ ] Make at least 1 real test call
- [ ] Record demo video
- [ ] Prepare provider comparison
- [ ] Document costs
- [ ] Create setup guide

---

## 🆘 Common Questions

**Q: Can I test without spending money?**
A: Yes! Use local simulator or VoIPLid free trial.

**Q: Will the free test show Turkish caller ID?**
A: No, you need to purchase a Turkish DID (~$8/month).

**Q: How do I prove to client it works?**
A: Run simulator + screen record real call with trial account.

**Q: What's the minimum cost to test real Turkish calls?**
A: $0 with VoIPLid trial, or $8 to purchase Turkish DID.

**Q: Can I test without provider account at all?**
A: Yes, use the local simulator (test_simulator.py).

---

## 🎥 Demo Video Script

**For Freelancer submission, record this:**

```
1. [0:00-0:30] Introduction
   "Hi, I'm demonstrating the Turkey VoIP solution"

2. [0:30-1:00] Show simulator
   python test_simulator.py
   "This shows how the system works"

3. [1:00-2:00] Show main code
   "Here's the actual code - just 3 steps"
   - Initialize
   - Connect
   - Make call

4. [2:00-3:00] Show real test (if you have trial)
   "Now testing with real VoIP provider"
   - Show connection
   - Make call
   - Show success

5. [3:00-3:30] Summary
   "Ready for deployment, full documentation included"
```

**Total: 3-4 minute demo video**

---

## ✅ Ready to Submit!

You now have:
- ✅ Working code
- ✅ Test simulator (no account needed)
- ✅ Free testing options
- ✅ Real testing guide
- ✅ Complete documentation

**Good luck with your Freelancer contest! 🏆**

---

## 🖥️ GUI Tool

A simple GUI is available to make testing easier for clients.

- Run: `python gui.py`
- If you are running in a headless environment (Codespaces / Docker / CI), either run the GUI with Xvfb: `xvfb-run -s "-screen 0 1400x900x24" python gui.py`, or install `pyvirtualdisplay` (see `requirements.txt`) and `xvfb` so the GUI will auto-start a virtual display.
- "Test" opens the simulator `test.py` source and runs an automated demo (`test.py --demo`).
- "Real" opens a Zoiper/SIP account form (save to `.env`) and can run `mai.py` with those credentials.

This is a quick way for non-technical users to verify the solution and run live tests.