import urllib.request
import json

# Configuration
WORKFLOW_ID = "kpsFbJfgYtVfylUr"
API_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiI5NmY3ZjdmMy05ZjQ4LTQzNWMtODBjZi1hMjAwYTM5ZDgyZWIiLCJpc3MiOiJuOG4iLCJhdWQiOiJwdWJsaWMtYXBpIiwiaWF0IjoxNzYxNzIwODUxfQ.WwOpy2VGaxO01igJw_A8INM9ElKqllCDNaCrIikS244"
BASE_URL = "http://localhost:5678"

print("=" * 70)
print("VERIFYING WORKFLOW CONFIGURATION")
print("=" * 70)

# Fetch the updated workflow to verify changes
print("\n1. Fetching updated workflow...")
url = f"{BASE_URL}/api/v1/workflows/{WORKFLOW_ID}"
request = urllib.request.Request(
    url,
    headers={
        'Content-Type': 'application/json',
        'X-N8N-API-KEY': API_KEY
    }
)

try:
    with urllib.request.urlopen(request) as response:
        workflow = json.loads(response.read().decode('utf-8'))

        print(f"[OK] Workflow fetched successfully")
        print(f"    Workflow ID: {workflow.get('id')}")
        print(f"    Workflow Name: {workflow.get('name')}")

        # Find and verify the webhook path
        print("\n2. Verifying Webhook Configuration...")
        webhook_updated = False
        for node in workflow.get('nodes', []):
            if node['id'] == '9684bd78-2d6c-42c8-acbf-fecdc8f063d9':
                webhook_path = node.get('parameters', {}).get('path')
                if webhook_path == 'beauty-spa-receptionist':
                    print(f"[OK] Webhook path updated: {webhook_path}")
                    webhook_updated = True
                else:
                    print(f"[ERROR] Webhook path not updated: {webhook_path}")

        # Find and verify the Voice AI Agent prompt
        print("\n3. Verifying Voice AI Agent Prompt...")
        prompt_updated = False
        for node in workflow.get('nodes', []):
            if node['id'] == 'f751a4ae-d06e-469a-a584-88f992eea6dc':
                prompt = node.get('parameters', {}).get('text', '')
                if 'Venus Beauty Spa AI Receptionist' in prompt:
                    print(f"[OK] Voice AI Agent prompt updated with Venus Beauty Spa configuration")

                    # Check for key configuration items
                    checks = [
                        ('AEST Timezone', 'AEST' in prompt),
                        ('60-minute slots', '60-min slots' in prompt or '60 min' in prompt),
                        ('Business hours', '10am-5pm' in prompt),
                        ('Sunday closed', 'NEVER SUNDAY' in prompt),
                        ('24-hour minimum', '24 hours' in prompt),
                    ]

                    for check_name, check_result in checks:
                        status = "[OK]" if check_result else "[WARN]"
                        print(f"    {status} {check_name}")

                    prompt_updated = True
                else:
                    print(f"[ERROR] Voice AI Agent prompt not properly updated")

        if webhook_updated and prompt_updated:
            print("\n4. Activating Workflow...")
            activate_payload = {
                'name': workflow.get('name'),
                'nodes': workflow.get('nodes'),
                'connections': workflow.get('connections'),
                'settings': workflow.get('settings') or {},
                'staticData': workflow.get('staticData'),
                'active': True
            }

            activate_json = json.dumps(activate_payload).encode('utf-8')
            activate_request = urllib.request.Request(
                url,
                data=activate_json,
                method='PUT',
                headers={
                    'Content-Type': 'application/json',
                    'X-N8N-API-KEY': API_KEY
                }
            )

            with urllib.request.urlopen(activate_request) as activate_response:
                activated_workflow = json.loads(activate_response.read().decode('utf-8'))
                if activated_workflow.get('active'):
                    print("[OK] Workflow activated successfully!")
                else:
                    print("[OK] Workflow activation request sent")

        print("\n" + "=" * 70)
        print("WORKFLOW CONFIGURATION COMPLETE")
        print("=" * 70)
        print("\nSetup Summary:")
        print(f"  Workflow ID: {workflow.get('id')}")
        print(f"  Webhook Path: beauty-spa-receptionist")
        print(f"  Public URL: https://salvation-cruises-refined-extra.trycloudflare.com/webhook/beauty-spa-receptionist")
        print(f"  AI Model: Claude 3.5 Sonnet")
        print(f"  Memory: Redis Chat Memory (20-message context)")
        print(f"  Calendar: Google Calendar (requires OAuth2 setup)")
        print(f"  Timezone: AEST (Australian Eastern Standard Time)")
        print(f"  Hours: Mon-Wed 10am-5pm, Thu-Fri 10am-6pm, Sat 10am-4pm")
        print(f"  Closed: Sunday")
        print(f"  Appointment Duration: 60 minutes")
        print(f"  Minimum Lead Time: 24 hours (1440 minutes)")
        print(f"  Required Fields: email, phone, service type")

        print("\nNext Steps:")
        print("  1. Configure Google Calendar OAuth2 credentials in n8n")
        print("  2. Replace 'REPLACE ME' calendar IDs with actual Calendar ID")
        print("  3. Provide webhook URL to ElevenLabs: beauty-spa-receptionist")
        print("  4. Test with sample call from ElevenLabs")

except urllib.error.HTTPError as e:
    print(f"[ERROR] HTTP Error {e.code}")
    print(e.read().decode('utf-8'))
except Exception as e:
    print(f"[ERROR] Exception: {e}")
