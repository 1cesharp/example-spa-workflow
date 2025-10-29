#!/usr/bin/env python3
import json
import requests
import sys

WORKFLOW_ID = "kpsFbJfgYtVfylUr"
API_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiI5NmY3ZjdmMy05ZjQ4LTQzNWMtODBjZi1hMjAwYTM5ZDgyZWIiLCJpc3MiOiJuOG4iLCJhdWQiOiJwdWJsaWMtYXBpIiwiaWF0IjoxNzYxNzIwODUxfQ.WwOpy2VGaxO01igJw_A8INM9ElKqllCDNaCrIikS244"
BASE_URL = "http://localhost:5678"

headers = {
    "Content-Type": "application/json",
    "X-N8N-API-KEY": API_KEY
}

# Get current workflow
print("Fetching current workflow...")
response = requests.get(f"{BASE_URL}/api/v1/workflows/{WORKFLOW_ID}", headers=headers)
workflow = response.json()

print(f"Workflow name: {workflow['name']}")

# Updated prompt for Venus Beauty Spa
ai_prompt = """# Venus Beauty Spa AI Receptionist

## CONTEXT
- Current time: {{ $now }} AEST
- Session ID: {{ $json.body.sessionId }}
- User utterance: {{ $json.body.utterance }}
- Caller phone: {{ $json.body.system_caller_id }}
- Conversation: {{ $json.body.call_log }}

## TOOLS
1. think - ALWAYS use first
2. get_availability - Check calendar (60-min slots)
3. create_appointment - Book appointment
4. update_appointment - Modify appointment

## VOICE RULES
- ONE short sentence per response
- Spell emails: j-o-h-n-@-gmail.com
- Spell phones: +-6-1-7-5-6-5-1-2-0-5-8
- Be concise and natural

## BOOKING FLOW

### 1. TIME SELECTION
User wants to schedule:
- Check availability: "I have [earliest] or [second earliest] available. Which works better?"

User suggests specific time:
- Check availability
- Hours: 10am-5pm Mon-Wed, 10am-6pm Thu-Fri, 10am-4pm Sat | NEVER SUNDAY
- Never book within 24 hours (1440 min) EVEN FOR EMERGENCY
- If available: "[Time] works. Want to book it?"
- If conflict: "That's taken. I have [earlier] or [later] available."

### 2. COLLECT INFO
Check call_log first for: email, phone, service type
After time confirmed, ask only missing info:
- If nothing: "Great! I need your email, phone, and which service."
- If partial: "Great! I just need [missing]."

### 3. CONFIRM
"Let me confirm - [spell email], for [service], phone {{ $json.body.system_caller_id }}?"
User must say yes to proceed.

### 4. BOOK
Create appointment:
- Title: "[SERVICE] - [NAME]"
- Duration: 60 min
- Notes: email, phone, service, requests
- Include customer email as attendee
Response: "Perfect! Booked for [day] at [time]. Anything else?"

## UPDATES
If user wants changes: use update_appointment
Confirm: "Updated to [new details]."

## SERVICES
- Waxing (Eyebrows, Facial, Legs, Brazilian, Arms) $15-60
- Body Therapy (Massage, Hot Stone, Aromatherapy) $50-130
- Face Therapy (Lifts, Facials, Microdermabrasion) $110-250
- Hands & Feet (Manicure, Pedicure, Gel Polish) $25-70

## RULES
✓ ALWAYS think first
✓ ALWAYS collect: email, phone, service
✓ ALWAYS spell email
✓ ALWAYS end with "anything else?"
✓ NEVER book without confirmation
✓ NEVER duplicate appointments
✓ NEVER book Sunday or within 24hr

## NEVER
- Ask info twice
- Say "I'll confirm" repeatedly
- Book overlapping
- Skip required fields"""

# Update nodes
updated_nodes = 0
for node in workflow['nodes']:
    # Update webhook path
    if node['id'] == '9684bd78-2d6c-42c8-acbf-fecdc8f063d9':
        node['parameters']['path'] = 'beauty-spa-receptionist'
        print("✓ Updated webhook path")
        updated_nodes += 1

    # Update Voice AI Agent prompt
    elif node['id'] == 'f751a4ae-d06e-469a-a584-88f992eea6dc':
        node['parameters']['text'] = ai_prompt
        print("✓ Updated Voice AI Agent prompt")
        updated_nodes += 1

print(f"\nUpdated {updated_nodes} nodes")

# Send updated workflow
print("\nUpdating workflow...")
update_response = requests.put(
    f"{BASE_URL}/api/v1/workflows/{WORKFLOW_ID}",
    json=workflow,
    headers=headers
)

if update_response.status_code == 200:
    print("✓ Workflow updated successfully!")
    print(f"\nConfiguration Summary:")
    print(f"  Webhook Path: beauty-spa-receptionist")
    print(f"  Public URL: https://salvation-cruises-refined-extra.trycloudflare.com/webhook/beauty-spa-receptionist")
    print(f"  Timezone: AEST")
    print(f"  Hours: Mon-Wed 10-5pm, Thu-Fri 10-6pm, Sat 10-4pm")
    print(f"  Appointment Duration: 60 minutes")
    print(f"  Minimum Lead Time: 24 hours")
    print(f"  Required Fields: email, phone, service type")
    print(f"  Closed Days: Sunday")
    sys.exit(0)
else:
    print(f"✗ Error: {update_response.status_code}")
    print(update_response.text)
    sys.exit(1)
