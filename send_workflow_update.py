import urllib.request
import json
import sys

# Configuration
WORKFLOW_ID = "kpsFbJfgYtVfylUr"
API_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiI5NmY3ZjdmMy05ZjQ4LTQzNWMtODBjZi1hMjAwYTM5ZDgyZWIiLCJpc3MiOiJuOG4iLCJhdWQiOiJwdWJsaWMtYXBpIiwiaWF0IjoxNzYxNzIwODUxfQ.WwOpy2VGaxO01igJw_A8INM9ElKqllCDNaCrIikS244"
BASE_URL = "http://localhost:5678"

# Load the modified workflow
print("Loading modified workflow...")
with open('C:/Test/claude/workflow_updated.json', 'r') as f:
    workflow = json.load(f)

# Extract only the fields that n8n API accepts for updates
update_payload = {
    'name': workflow.get('name'),
    'nodes': workflow.get('nodes'),
    'connections': workflow.get('connections'),
    'settings': workflow.get('settings') or {},
    'staticData': workflow.get('staticData')
}

# Prepare the request
print("Preparing workflow update request...")
workflow_json = json.dumps(update_payload).encode('utf-8')

url = f"{BASE_URL}/api/v1/workflows/{WORKFLOW_ID}"
request = urllib.request.Request(
    url,
    data=workflow_json,
    method='PUT',
    headers={
        'Content-Type': 'application/json',
        'X-N8N-API-KEY': API_KEY
    }
)

# Send the request
print("Sending workflow update to n8n...")
try:
    with urllib.request.urlopen(request) as response:
        status_code = response.status
        response_data = response.read().decode('utf-8')

        print(f"Response status: {status_code}")

        if status_code == 200:
            result = json.loads(response_data)
            print("\n[SUCCESS] Workflow updated successfully!")
            print(f"Workflow ID: {result.get('id')}")
            print(f"Workflow Name: {result.get('name')}")
            print(f"Active: {result.get('active')}")
            print("\nConfiguration Summary:")
            print(f"  Webhook Path: beauty-spa-receptionist")
            print(f"  Public URL: https://salvation-cruises-refined-extra.trycloudflare.com/webhook/beauty-spa-receptionist")
            print(f"  Timezone: AEST")
            print(f"  Hours: Mon-Wed 10-5pm, Thu-Fri 10-6pm, Sat 10-4pm")
            print(f"  Appointment Duration: 60 minutes")
            print(f"  Minimum Lead Time: 24 hours")
            print(f"  Closed Days: Sunday")
        else:
            print(f"\n[ERROR] Failed to update workflow")
            print(f"Response: {response_data}")

except urllib.error.HTTPError as e:
    print(f"\n[ERROR] HTTP Error {e.code}")
    print(e.read().decode('utf-8'))
except Exception as e:
    print(f"\n[ERROR] Exception: {e}")
