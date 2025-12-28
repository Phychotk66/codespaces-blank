# Zoiper Setup & Verification Guide 🔧

This guide shows how to configure Zoiper with your SIP account and how to verify live registration and calls (including capture and analysis with tcpdump/Wireshark).

---

## Overview

- Purpose: Verify your VoIP account works with Zoiper and confirm Turkey outbound and Turkish caller ID behavior.
- Scope: Desktop/mobile Zoiper setup, test calls, SIP capture, and a verification checklist.

---

## Prerequisites

- Zoiper (desktop or mobile): https://www.zoiper.com/en/voip-softphone/download/current
- SIP account credentials (username, password, domain/realm, optionally outbound proxy)
- Optional: `tcpdump` and Wireshark for packet captures
- If testing Turkish outbound: a provider that allows Turkey outbound and (optionally) a Turkish DID for caller ID

---

## 1) Configure Zoiper (Desktop)

1. Open Zoiper → Settings → Accounts → Add account
2. Choose account type: SIP
3. Fill in account settings:
   - Username: `2233594033` (example)
   - Password: your SIP password (do not store in repo)
   - Domain / Realm / SIP domain: `sip2sip.info` (or your provider)
   - Outbound Proxy: `proxy.sipthor.net` (if required by provider)
   - Transport: UDP (or TCP/TLS per provider recommendation)
   - Caller ID / Display name: set your Turkish DID (e.g., `+902121234567`) if provider has assigned one
4. Network & NAT:
   - If behind NAT, enable STUN (e.g., `stun.l.google.com:19302`) or use the provider's recommended settings
   - Set RTP port range if configurable (10000–20000 UDP typical)
5. Codecs:
   - Prefer `PCMU` (G.711 µ-law), `PCMA` (G.711 a-law) for compatibility
   - Optionally enable `opus` if your provider supports it
6. Save and attempt registration

Expected: Account shows **Registered** in Zoiper within a few seconds.

---

## 2) Verify Registration (What to look for)

- Zoiper status: **Registered** or **Online**
- Server responses in logs: `REGISTER` → `200 OK`
- If registration fails: check username/password/realm/outbound proxy and transport

---

## 3) Make test calls

- Step A — SIP-to-SIP test (fast, free):
  - Call `sip:test@sip2sip.info` (or other known SIP user)
  - Expect ringing and answer if remote user exists

- Step B — Real call test (Turkey outbound):
  - Call a Turkish mobile number, e.g., `+905551234567`
  - Verify call connects and audio works
  - Check whether your caller ID is shown as your Turkish DID (if you have one)

---

## 4) Capture SIP traffic (tcpdump/Wireshark)

1. Start capture on the machine running Zoiper or on the network path:

```bash
sudo tcpdump -n -i any port 5060 -w sip_capture.pcap
# (For RTP capturing, capture UDP ports 10000-20000)
sudo tcpdump -n -i any udp portrange 10000-20000 -w rtp_capture.pcap
```

2. Stop after the test and open `.pcap` in Wireshark
3. Filter by `sip` to see REGISTER/INVITE responses
4. Verify sequences:
   - REGISTER → 200 OK
   - INVITE → 200 OK (or 183/180→200)
   - For RTP audio, verify RTP packets flowing between endpoints

---

## 5) Common troubleshooting

- Registration failing:
  - Wrong realm, username, password
  - Transport mismatch (try UDP/TCP/TLS)
  - Outbound proxy required but not set
- One-way audio or no audio:
  - NAT issue: enable STUN or media relay
  - RTP ports blocked (open UDP 10000–20000)
- Call rejected with 403/486/603:
  - Provider is blocking outbound to that destination
  - Contact provider support to enable Turkey outbound

---

## 6) KYC and Turkey outbound checklist

- For production Turkish caller ID, you typically need a KYC-verified account and a Turkish DID from the provider
- Provider checks:
  - Is Turkey outbound allowed on account?
  - Is a Turkish DID assigned and verified for your account?
  - Are there any restrictions (e.g., max concurrent calls, geo restrictions)?
- If KYC required: prepare documents (company ID, address, contact person) and follow provider KYC flow

Suggested providers:
- DIDWW (enterprise-grade, supports Turkish DIDs)
- VoIPLid (free trial for testing real calls)
- Local SIP trunk providers that explicitly support Turkey outbound and DIDs

---

## 7) Additional CLI tests (pjsua)

If you prefer to test from command line with PJSIP's `pjsua`:

```bash
pjsua --id sip:USERNAME@sip2sip.info --registrar sip:sip2sip.info --proxy sip:proxy.sipthor.net --username USERNAME --password YOUR_PASS sip:test@sip2sip.info
```

Watch stdout for `Registration complete` and `Call is established` messages.

---

## 8) Verification checklist (tick when done)

- [ ] Zoiper account configured and shows **Registered**
- [ ] SIP REGISTER responses are 200 OK (capture verified)
- [ ] SIP INVITE → 200 OK when calling test user or number (capture verified)
- [ ] RTP packets seen during call (audio flows)
- [ ] Caller ID shown correctly to recipient (if you have Turkish DID)
- [ ] Provider has Turkey outbound enabled (provider portal or support confirmation)

---

## 9) Next steps for automation

- Implement automated **live-test** script that:
  - Registers with provider
  - Places a call to a test SIP URI / PSTN number
  - Verifies SIP response codes and RTP flows
  - Saves tcpdump output for audit

If you'd like, I can implement that script next.

---

## Security note

- Never store real passwords in source control. Use environment variables or prompt for secrets at runtime (we added `.env.example` to the repo).

---

## Questions or custom provider?

Tell me which provider you plan to use (sip2sip, VoIPLid, DIDWW, etc.) and I’ll add exact Zoiper settings and a short provider-specific checklist.
