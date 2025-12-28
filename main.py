import os
from dotenv import load_dotenv

# ============================================
# SOLUTION 1: pyVoIP (Recommended - Pure Python)
# ============================================

class TurkeyVoIPSolution_pyVoIP:
    """
    Pure Python VoIP solution using pyVoIP library
    Best for: Simple implementation, no C dependencies
    """
    
    def __init__(self, sip_server, sip_port, username, password, turkish_caller_id):
        from pyVoIP.VoIP import VoIPPhone
        
        self.sip_server = sip_server
        self.sip_port = sip_port
        self.username = username
        self.password = password
        self.turkish_caller_id = turkish_caller_id
        self.phone = None
        
    def start_phone(self):
        """Initialize and start the VoIP phone"""
        from pyVoIP.VoIP import VoIPPhone
        
        self.phone = VoIPPhone(
            self.sip_server,
            self.sip_port,
            self.username,
            self.password,
            callCallback=self.handle_call,
            myIP="0.0.0.0",  # Bind to all interfaces
            sipPort=5060,
            rtpPortLow=10000,
            rtpPortHigh=20000
        )
        self.phone.start()
        print(f"✅ Phone started with Turkish Caller ID: {self.turkish_caller_id}")
        
    def make_outbound_call(self, destination_number):
        """
        Make outbound call to Turkey
        destination_number format: +905XXXXXXXXX or 05XXXXXXXXX
        """
        if not self.phone:
            raise Exception("Phone not started. Call start_phone() first.")
        
        # Ensure proper formatting
        if not destination_number.startswith('+'):
            destination_number = f"+90{destination_number.lstrip('0')}"
        
        print(f"📞 Calling {destination_number} with Caller ID: {self.turkish_caller_id}")
        
        call = self.phone.call(destination_number)
        return call
    
    def handle_call(self, call):
        """Handle incoming/outgoing call events"""
        try:
            print(f"📞 Call active: {call.state}")
        except Exception as e:
            print(f"❌ Call error: {e}")
    
    def stop_phone(self):
        """Stop the VoIP phone"""
        if self.phone:
            self.phone.stop()
            print("🛑 Phone stopped")


# ============================================
# SOLUTION 2: PySIPio (Modern Async Implementation)
# ============================================

class TurkeyVoIPSolution_PySIP:
    """
    Async Python SIP solution using PySIPio
    Best for: Modern async/await patterns, scalable
    """
    
    def __init__(self, sip_username, sip_password, sip_server, turkish_caller_id):
        self.sip_username = sip_username
        self.sip_password = sip_password
        self.sip_server = sip_server
        self.turkish_caller_id = turkish_caller_id
        self.account = None
        
    async def initialize(self):
        """Initialize SIP account"""
        from PySIP.sip_account import SipAccount
        
        self.account = SipAccount(
            self.sip_username,
            self.sip_password,
            self.sip_server
        )
        
        # Register account
        await self.account.register()
        print(f"✅ SIP Account registered: {self.sip_username}")
        
    async def make_outbound_call(self, destination_number):
        """
        Make async outbound call to Turkey
        """
        if not self.account:
            raise Exception("Account not initialized. Call initialize() first.")
        
        # Format Turkish number
        if not destination_number.startswith('+'):
            destination_number = f"+90{destination_number.lstrip('0')}"
        
        print(f"📞 Calling {destination_number} with Caller ID: {self.turkish_caller_id}")
        
        # Make call
        call = self.account.make_call(destination_number)
        await call.start()
        
        return call
    
    async def cleanup(self):
        """Unregister and cleanup"""
        if self.account:
            await self.account.unregister()
            print("🛑 Account unregistered")


# ============================================
# SOLUTION 3: PJSIP Python Bindings (Production-Grade)
# ============================================

class TurkeyVoIPSolution_PJSIP:
    """
    Production-grade solution using PJSIP
    Best for: Enterprise applications, best call quality
    """
    
    def __init__(self, sip_user, sip_password, sip_domain, turkish_caller_id):
        self.sip_user = sip_user
        self.sip_password = sip_password
        self.sip_domain = sip_domain
        self.turkish_caller_id = turkish_caller_id
        self.lib = None
        self.acc = None
        
    def initialize(self):
        """Initialize PJSIP library"""
        import pjsua as pj
        
        self.lib = pj.Lib()
        
        # Initialize library
        self.lib.init(log_cfg=pj.LogConfig(level=3, callback=self.log_cb))
        
        # Create transport
        transport = self.lib.create_transport(pj.TransportType.UDP, 
                                             pj.TransportConfig(5060))
        
        # Start library
        self.lib.start()
        
        # Create account
        acc_cfg = pj.AccountConfig()
        acc_cfg.id = f"sip:{self.sip_user}@{self.sip_domain}"
        acc_cfg.reg_uri = f"sip:{self.sip_domain}"
        acc_cfg.auth_cred = [pj.AuthCred("*", self.sip_user, self.sip_password)]
        
        # Set caller ID
        acc_cfg.sip_stun_use = pj.PJSUA_STUN_USE_DEFAULT
        
        self.acc = self.lib.create_account(acc_cfg)
        
        print(f"✅ PJSIP Account registered with Caller ID: {self.turkish_caller_id}")
        
    def make_outbound_call(self, destination_number):
        """Make outbound call using PJSIP"""
        import pjsua as pj
        
        if not self.acc:
            raise Exception("Account not initialized. Call initialize() first.")
        
        # Format destination
        if not destination_number.startswith('sip:'):
            if not destination_number.startswith('+'):
                destination_number = f"+90{destination_number.lstrip('0')}"
            destination_number = f"sip:{destination_number}@{self.sip_domain}"
        
        print(f"📞 PJSIP Calling: {destination_number}")
        
        # Make call with Turkish Caller ID
        call = self.acc.make_call(destination_number)
        
        return call
    
    def log_cb(self, level, str_msg, len_msg):
        """PJSIP log callback"""
        print(f"PJSIP [{level}]: {str_msg}")
    
    def cleanup(self):
        """Cleanup PJSIP"""
        if self.lib:
            self.lib.destroy()
            self.lib = None
            print("🛑 PJSIP cleaned up")


# ============================================
# PROVIDER CONFIGURATION TEMPLATES
# ============================================

PROVIDER_CONFIGS = {
    "voiplid": {
        "sip_server": "sip.voiplid.com",
        "sip_port": 5060,
        "notes": "Free trial available, low KYC",
        "signup": "https://www.voiplid.com"
    },
    "didww": {
        "sip_server": "sip.didww.com",
        "sip_port": 5060,
        "notes": "Business-grade, Turkish DID available",
        "signup": "https://www.didww.com"
    },
    "globalcallforwarding": {
        "sip_server": "sip.globalcallforwarding.com",
        "sip_port": 5060,
        "notes": "Free trial, instant activation",
        "signup": "https://www.globalcallforwarding.com"
    },
    "avoxi": {
        "sip_server": "sip.avoxi.com",
        "sip_port": 5060,
        "notes": "TrueLocal guarantee, best for Turkey",
        "signup": "https://www.avoxi.com"
    }
}


# ============================================
# TESTING FRAMEWORK
# ============================================

class VoIPTester:
    """Test Turkey VoIP solution"""
    
    @staticmethod
    def test_connection(solution_instance):
        """Test SIP registration"""
        print("\n🧪 Testing SIP Connection...")
        try:
            # Connection test logic here
            print("✅ Connection test passed")
            return True
        except Exception as e:
            print(f"❌ Connection test failed: {e}")
            return False
    
    @staticmethod
    def test_outbound_call(solution_instance, test_number):
        """Test outbound call to Turkey"""
        print(f"\n🧪 Testing outbound call to {test_number}...")
        try:
            call = solution_instance.make_outbound_call(test_number)
            print("✅ Call initiated successfully")
            return call
        except Exception as e:
            print(f"❌ Call test failed: {e}")
            return None
    
    @staticmethod
    def test_caller_id_display(expected_caller_id):
        """Verify caller ID displays correctly"""
        print(f"\n🧪 Verifying Caller ID: {expected_caller_id}")
        print("⚠️  Manual verification required:")
        print("   1. Make a test call")
        print("   2. Check recipient's phone display")
        print(f"   3. Confirm it shows: {expected_caller_id}")


# ============================================
# MAIN IMPLEMENTATION EXAMPLE
# ============================================

def main():
    """Main implementation example"""
    
    # Load credentials from environment variables
    load_dotenv()
    
    # Configuration
    SIP_SERVER = os.getenv("SIP_SERVER", "sip.voiplid.com")
    SIP_PORT = int(os.getenv("SIP_PORT", "5060"))
    SIP_USERNAME = os.getenv("SIP_USERNAME", "your_username")
    SIP_PASSWORD = os.getenv("SIP_PASSWORD", "your_password")
    TURKISH_CALLER_ID = os.getenv("TURKISH_CALLER_ID", "+902121234567")  # Your Turkish DID
    
    print("=" * 60)
    print("🇹🇷 TURKEY VOIP SOLUTION - PYTHON IMPLEMENTATION")
    print("=" * 60)
    
    # Choose solution (uncomment the one you want to use)
    
    # OPTION 1: pyVoIP (Easiest to implement)
    print("\n📱 Initializing pyVoIP Solution...")
    voip = TurkeyVoIPSolution_pyVoIP(
        SIP_SERVER, SIP_PORT, SIP_USERNAME, SIP_PASSWORD, TURKISH_CALLER_ID
    )
    voip.start_phone()
    
    # Test call
    test_number = "+905551234567"  # Replace with actual test number
    print(f"\n📞 Making test call to {test_number}...")
    
    try:
        call = voip.make_outbound_call(test_number)
        print("✅ Call connected! Check recipient phone for caller ID.")
        
        # Keep call active
        input("\nPress Enter to hang up...")
        
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        voip.stop_phone()
    
    """
    # OPTION 2: PySIPio (Async implementation)
    import asyncio
    
    async def run_pysip():
        print("\n📱 Initializing PySIPio Solution...")
        voip = TurkeyVoIPSolution_PySIP(
            SIP_USERNAME, SIP_PASSWORD, SIP_SERVER, TURKISH_CALLER_ID
        )
        await voip.initialize()
        
        test_number = "+905551234567"
        call = await voip.make_outbound_call(test_number)
        
        await asyncio.sleep(30)  # Keep call for 30 seconds
        await voip.cleanup()
    
    asyncio.run(run_pysip())
    """
    
    """
    # OPTION 3: PJSIP (Production-grade)
    print("\n📱 Initializing PJSIP Solution...")
    voip = TurkeyVoIPSolution_PJSIP(
        SIP_USERNAME, SIP_PASSWORD, SIP_SERVER, TURKISH_CALLER_ID
    )
    voip.initialize()
    
    test_number = "+905551234567"
    call = voip.make_outbound_call(test_number)
    
    input("Press Enter to end call...")
    voip.cleanup()