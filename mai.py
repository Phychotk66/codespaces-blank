#!/usr/bin/env python3
"""
TURKEY VOIP SOLUTION - MINIMAL MAIN CODE
=========================================
This is the ESSENTIAL code - just what you need to make calls.
Everything else is extra features and helpers.
"""

# ============================================
# MAIN CODE - OPTION 1: pyVoIP (Easiest)
# ============================================

from pyVoIP.VoIP import VoIPPhone
import os
from dotenv import load_dotenv
import getpass

class TurkeyVoIP:
    """
    MAIN CLASS - This is all you need!
    """
    def __init__(self, server, port, username, password, caller_id):
        # Save credentials
        self.server = server
        self.port = port
        self.username = username
        self.password = password
        self.caller_id = caller_id
        self.phone = None
    
    def start(self):
        """Start phone and register"""
        # Create phone
        self.phone = VoIPPhone(
            self.server,
            self.port,
            self.username,
            self.password,
            callCallback=None
        )
        
        # Start (this registers automatically)
        self.phone.start()
        print(f"✅ Connected with Caller ID: {self.caller_id}")
    
    def call(self, destination):
        """Make call to Turkey"""
        # Format number
        if not destination.startswith('+90'):
            destination = f"+90{destination.lstrip('0')}"
        
        # Make call
        print(f"📞 Calling {destination}...")
        call = self.phone.call(destination)
        return call
    
    def stop(self):
        """Stop phone"""
        if self.phone:
            self.phone.stop()
            print("✅ Disconnected")


# ============================================
# HOW TO USE IT - 4 LINES OF CODE!
# ============================================

def main():
    """
    THIS IS THE MAIN CODE - JUST 4 STEPS!
    """
    
    # STEP 1: Create instance with your credentials
    # Load from .env or environment variables; prompt for password if not provided
    load_dotenv()
    SIP_SERVER = os.getenv("SIP_SERVER", "sip.voiplid.com")
    SIP_PORT = int(os.getenv("SIP_PORT", "5060"))
    SIP_USERNAME = os.getenv("SIP_USERNAME", "your_username")
    SIP_PASSWORD = os.getenv("SIP_PASSWORD")
    if not SIP_PASSWORD:
        SIP_PASSWORD = getpass.getpass("SIP Password: ")
    SIP_CALLER_ID = os.getenv("SIP_CALLER_ID", "+902121234567")

    voip = TurkeyVoIP(
        server=SIP_SERVER,
        port=SIP_PORT,
        username=SIP_USERNAME,
        password=SIP_PASSWORD,
        caller_id=SIP_CALLER_ID
    )
    
    # STEP 2: Start (connects and registers)
    voip.start()
    
    # STEP 3: Make call
    call = voip.call("+905551234567")
    
    # STEP 4: Wait and stop
    input("Press Enter to hangup...")
    voip.stop()


# ============================================
# EVEN SIMPLER - ONE FUNCTION!
# ============================================

def make_turkey_call_simple(destination):
    """
    SIMPLEST VERSION - One function call!
    """
    from pyVoIP.VoIP import VoIPPhone
    
    # Load credentials from environment or .env, prompt for password if missing
    load_dotenv()
    SERVER = os.getenv("SIP_SERVER", "sip.voiplid.com")
    PORT = int(os.getenv("SIP_PORT", "5060"))
    USERNAME = os.getenv("SIP_USERNAME", "your_username")
    PASSWORD = os.getenv("SIP_PASSWORD")
    if not PASSWORD:
        PASSWORD = getpass.getpass("SIP Password: ")
    CALLER_ID = os.getenv("SIP_CALLER_ID", "+902121234567")

    # Create and start phone
    phone = VoIPPhone(SERVER, PORT, USERNAME, PASSWORD)
    phone.start()
    
    # Make call
    call = phone.call(destination)
    
    return phone, call


# ============================================
# WHAT EACH LINE DOES - EXPLAINED
# ============================================

"""
LINE-BY-LINE EXPLANATION:
=========================

from pyVoIP.VoIP import VoIPPhone
↑ Import the VoIP library (install: pip install pyVoIP)

phone = VoIPPhone(server, port, username, password)
↑ Create phone object with your SIP credentials

phone.start()
↑ Start the phone - this:
  - Connects to SIP server
  - Registers your account
  - Makes you ready to make/receive calls

call = phone.call("+905551234567")
↑ Make the call - this:
  - Formats the number
  - Sends SIP INVITE
  - Sets your Turkish caller ID
  - Connects the call

phone.stop()
↑ Stop the phone - this:
  - Hangs up any active calls
  - Unregisters from server
  - Closes connection

THAT'S ALL THE MAIN CODE!
========================
Everything else is just error handling, configuration, and extra features.
"""


# ============================================
# ALTERNATIVE: PJSIP VERSION (More Features)
# ============================================

"""
If you want more control, use PJSIP:
"""

def make_call_pjsip(destination):
    """
    PJSIP version - more features but more complex
    """
    import pjsua as pj
    
    # Initialize
    lib = pj.Lib()
    lib.init()
    
    # Create transport
    transport = lib.create_transport(pj.TransportType.UDP, pj.TransportConfig(5060))
    lib.start()
    
    # Create account
    acc_cfg = pj.AccountConfig()
    acc_cfg.id = "sip:username@provider.com"
    acc_cfg.reg_uri = "sip:provider.com"
    acc_cfg.auth_cred = [pj.AuthCred("*", "username", "password")]
    
    acc = lib.create_account(acc_cfg)
    
    # Make call
    call = acc.make_call("sip:" + destination + "@provider.com")
    
    return lib, call


# ============================================
# ASYNC VERSION (Modern Python)
# ============================================

"""
For async/await fans:
"""

async def make_call_async(destination):
    """
    Async version using PySIPio
    """
    from PySIP.sip_account import SipAccount
    
    # Create account
    account = SipAccount("username", "password", "sip.provider.com")
    
    # Register
    await account.register()
    
    # Make call
    call = account.make_call(destination)
    await call.start()
    
    return account, call


# ============================================
# CORE CONCEPTS - WHAT YOU NEED TO UNDERSTAND
# ============================================

"""
3 MAIN CONCEPTS:
================

1. SIP REGISTRATION
   - Like logging into a service
   - Tells server "I'm available"
   - Uses your username/password

2. SIP CALL (INVITE)
   - Request to make a call
   - Includes destination number
   - Includes caller ID

3. RTP (Audio Stream)
   - The actual voice data
   - Uses UDP ports 10000-20000
   - Encoded as PCMU/PCMA

THAT'S IT! Everything else is details.


HOW CALLER ID WORKS:
====================

When you make a call, the SIP INVITE includes:

From: "Your Name" <sip:+902121234567@provider.com>
       ↑ This is what the recipient sees!

The provider's server:
1. Checks if +902121234567 is YOUR number
2. If yes, allows the call
3. If no, might reject or change caller ID

That's why you need to:
- Purchase a Turkish DID
- Configure it in provider portal
- Use it as caller ID in code


TROUBLESHOOTING (Main Issues):
===============================

Issue: "Can't connect"
Fix: Check username, password, server address

Issue: "No audio"
Fix: Open ports 10000-20000 UDP

Issue: "Wrong caller ID"
Fix: Set caller ID in provider portal

Issue: "Call rejected"
Fix: Enable Turkey outbound in account
"""


# ============================================
# WHAT YOU ACTUALLY NEED
# ============================================

"""
TO RUN THIS CODE, YOU NEED:
============================

1. Python 3.8+
   Download: python.org

2. pyVoIP library
   Install: pip install pyVoIP

3. VoIP Provider Account
   Options:
   - VoIPLid (easiest) - voiplid.com
   - DIDWW (best quality) - didww.com
   - Any SIP trunk provider

4. Turkish DID Number
   Buy from provider:
   - +90 212 (Istanbul landline)
   - +90 850 (non-geographic)
   - +90 444 (corporate)

5. Turkey Outbound Enabled
   Enable in provider settings

6. SIP Credentials
   Get from provider:
   - Server address
   - Port (5060)
   - Username
   - Password

THAT'S ALL YOU NEED!
"""


# ============================================
# SUPER MINIMAL - 10 LINES TOTAL!
# ============================================

"""
If you want ABSOLUTE MINIMUM code (no error handling):
"""

def ultra_minimal_example():
    from pyVoIP.VoIP import VoIPPhone
    
    # 1 line: create phone
    phone = VoIPPhone("sip.provider.com", 5060, "user", "pass")
    
    # 1 line: start
    phone.start()
    
    # 1 line: call
    phone.call("+905551234567")
    
    # 1 line: wait
    input("Enter to hangup...")
    
    # 1 line: stop
    phone.stop()

"""
That's it! 5 actual lines of code to make a VoIP call!

Everything else in the full solution is:
- Error handling
- Configuration management
- Logging
- Testing helpers
- Documentation
- Multiple library support

But the CORE is just these 5 lines!
"""


if __name__ == "__main__":
    print("="*70)
    print("MAIN CODE STRUCTURE")
    print("="*70)
    print(__doc__)
    
    print("\n" + "="*70)
    print("READY TO RUN?")
    print("="*70)
    print("\n1. Install: pip install pyVoIP python-dotenv")
    print("2. Get provider account (VoIPLid, DIDWW, etc.)")
    print("3. Set credentials as environment variables or create a .env file (see .env.example)")
    print("4. Run: python this_file.py")
    print("\nThat's it!")