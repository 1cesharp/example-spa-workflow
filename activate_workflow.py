import urllib.request
import json

# Configuration
WORKFLOW_ID = "kpsFbJfgYtVfylUr"
API_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiI5NmY3ZjdmMy05ZjQ4LTQzNWMtODBjZi1hMjAwYTM5ZDgyZWIiLCJpc3MiOiJuOG4iLCJhdWQiOiJwdWJsaWMtYXBpIiwiaWF0IjoxNzYxNzIwODUxfQ.WwOpy2VGaxO01igJw_A8INM9ElKqllCDNaCrIikS244"
BASE_URL = "http://localhost:5678"

print("\n" + "=" * 70)
print("ACTIVATING WORKFLOW")
print("=" * 70)

# Try the activation endpoint
url = f"{BASE_URL}/api/v1/workflows/{WORKFLOW_ID}/activate"
request = urllib.request.Request(
    url,
    data=b'{}',
    method='POST',
    headers={
        'Content-Type': 'application/json',
        'X-N8N-API-KEY': API_KEY
    }
)

try:
    with urllib.request.urlopen(request) as response:
        result = json.loads(response.read().decode('utf-8'))
        print(f"[OK] Workflow activation request successful")
        print(f"    Status Code: {response.status}")
        print(f"    Workflow ID: {result.get('id')}")
        print(f"    Workflow Active: {result.get('active')}")

        print("\n" + "=" * 70)
        print("SETUP COMPLETE - READY FOR TESTING")
        print("=" * 70)
        print("\nConfiguration Summary:")
        print(f"  Workflow: Automated Phone Receptionist for Scheduling")
        print(f"  Webhook Path: beauty-spa-receptionist")
        print(f"  Public URL: https://salvation-cruises-refined-extra.trycloudflare.com/webhook/beauty-spa-receptionist")
        print(f"  AI Model: Claude 3.5 Sonnet")
        print(f"  Memory Backend: Redis Chat Memory")
        print(f"  Calendar: Google Calendar")
        print(f"\nBusiness Configuration (Venus Beauty Spa):")
        print(f"  Timezone: AEST")
        print(f"  Operating Hours: Mon-Wed 10-5pm, Thu-Fri 10-6pm, Sat 10-4pm")
        print(f"  Closed: Sunday")
        print(f"  Appointment Duration: 60 minutes")
        print(f"  Minimum Lead Time: 24 hours")
        print(f"  Required Fields: email, phone, service type")
        print(f"\nPending Configuration:")
        print(f"  1. Google Calendar OAuth2 - Connect your Google account")
        print(f"  2. Replace Calendar IDs - Update 'REPLACE ME' with actual Calendar ID")
        print(f"  3. ElevenLabs Setup - Provide webhook URL to ElevenLabs")
        print(f"\nNext: Configure Google Calendar credentials in n8n UI")

except urllib.error.HTTPError as e:
    error_msg = e.read().decode('utf-8')
    print(f"[ERROR] HTTP {e.code}: {error_msg}")

    # If activation fails, check if it might already be active
    if 'already been activated' in error_msg or 'already active' in error_msg.lower():
        print("\n[INFO] Workflow may already be active, verifying status...")

        # Fetch to check status
        check_url = f"{BASE_URL}/api/v1/workflows/{WORKFLOW_ID}"
        check_request = urllib.request.Request(
            check_url,
            headers={
                'Content-Type': 'application/json',
                'X-N8N-API-KEY': API_KEY
            }
        )

        try:
            with urllib.request.urlopen(check_request) as response:
                workflow = json.loads(response.read().decode('utf-8'))
                print(f"\nWorkflow Status: {'Active' if workflow.get('active') else 'Inactive'}")

                if not workflow.get('active'):
                    print("\n[INFO] Attempting deactivate + activate workaround...")
                    # Try deactivate first
                    deactivate_url = f"{BASE_URL}/api/v1/workflows/{WORKFLOW_ID}/deactivate"
                    deactivate_request = urllib.request.Request(
                        deactivate_url,
                        data=b'{}',
                        method='POST',
                        headers={
                            'Content-Type': 'application/json',
                            'X-N8N-API-KEY': API_KEY
                        }
                    )

                    with urllib.request.urlopen(deactivate_request) as deactivate_response:
                        print("[OK] Deactivated workflow")

                    # Now activate
                    with urllib.request.urlopen(request) as activate_response:
                        activate_result = json.loads(activate_response.read().decode('utf-8'))
                        print(f"[OK] Workflow activated: {activate_result.get('active')}")

        except Exception as check_error:
            print(f"[ERROR] Could not verify status: {check_error}")

except Exception as e:
    print(f"[ERROR] Exception: {e}")
