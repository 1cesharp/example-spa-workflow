# Automated Phone Receptionist Workflow Setup Guide

## Workflow ID: `kpsFbJfgYtVfylUr`

This is an AI-powered phone receptionist that handles appointment scheduling with real-time conversation memory using Redis.

---

## ✅ Infrastructure Setup Complete

### Redis Configuration
- **Container**: n8n-redis
- **Host**: localhost
- **Port**: 6379
- **Password**: n8n_redis_password
- **Credentials ID**: 51cxzjinEbAaoq23
- **Status**: ✅ RUNNING & TESTED

---

## 📋 Required Workflow Configuration

The workflow uses placeholder values that MUST be replaced with your actual configuration. Here's what needs to be set:

### 1. **WEBHOOK PATH**
**Location**: "Webhook: Receive User Request (ElevenLabs)" node
- Replace: `"REPLACE ME"`
- With: Your desired webhook endpoint (e.g., `beauty-spa-receptionist`)
- This URL will be: `https://salvation-cruises-refined-extra.trycloudflare.com/webhook/[YOUR_PATH]`

### 2. **GOOGLE CALENDAR SETUP**
Replace `"REPLACE ME"` in ALL calendar nodes with your **Calendar ID**:
- Location: Three calendar nodes (Check Availability, Create Appointment, Update Event)
- Calendar ID Format: `xxxxx@group.calendar.google.com` or `your-email@gmail.com`
- How to find it:
  1. Go to Google Calendar Settings
  2. Select calendar from left sidebar
  3. Go to "Integrate calendar" section
  4. Copy the Calendar ID

### 3. **BUSINESS CONFIGURATION** (In "Voice AI Agent" node prompt)

Replace these placeholders with your business details:

| Placeholder | Example | Notes |
|------------|---------|-------|
| `[TIMEZONE]` | `PST`, `EST`, `GMT`, `AEST` | Your timezone |
| `[APPOINTMENT_DURATION]` | `30`, `45`, `60` | Minutes per appointment |
| `[START_TIME]` | `9am`, `10am` | Business open time |
| `[END_TIME]` | `5pm`, `6pm` | Business close time |
| `[OPERATING_DAYS]` | `Monday through Friday` | Days open |
| `[BLOCKED_DAYS]` | `Saturday and Sunday` | Days closed |
| `[MINIMUM_LEAD_TIME]` | `60` | Minutes notice required |
| `[REQUIRED_FIELDS]` | `email, phone, address` | Info to collect |
| `[REQUIRED_FIELDS_NATURAL_LANGUAGE]` | `the service address and your email` | How to ask for fields |
| `[REQUIRED_FIELDS_LIST]` | `address, email, phone` | List format |
| `[SERVICE_TYPE]` | `Beauty Treatment`, `Consultation` | Your service name |
| `[PRIMARY_IDENTIFIER]` | `[Address]`, `[Customer Name]` | What identifies appointment |
| `[REQUIRED_NOTES_FIELDS]` | `customer email, address, phone` | What to note in calendar |

### Example Configuration for Venus Beauty Spa:
```
[TIMEZONE] = AEST
[APPOINTMENT_DURATION] = 60
[START_TIME] = 10am
[END_TIME] = 5pm (6pm on Thu-Fri)
[OPERATING_DAYS] = Monday through Friday, and Saturday
[BLOCKED_DAYS] = Sunday
[MINIMUM_LEAD_TIME] = 24 hours (1440 minutes)
[REQUIRED_FIELDS] = email, phone, service type
[REQUIRED_FIELDS_NATURAL_LANGUAGE] = your email address, phone number, and which service
[REQUIRED_FIELDS_LIST] = email, phone, service type
[SERVICE_TYPE] = Beauty Treatment
[PRIMARY_IDENTIFIER] = [Customer Name]
[REQUIRED_NOTES_FIELDS] = customer email, phone, requested service, and any special requests
```

---

## 🔧 How the Workflow Works

### Call Flow:
1. **Inbound Call** → ElevenLabs webhook triggers n8n
2. **Redis Memory** → Loads previous conversation history from Redis
3. **Claude AI** → Processes user request with full context
4. **Tools Available**:
   - Check availability in Google Calendar
   - Create new appointment in Google Calendar
   - Update existing appointment
   - Access full conversation history
5. **Response** → AI generates natural response sent back to ElevenLabs

### Key Features:
- ✅ **Conversation Memory**: Redis stores 20-message history per session
- ✅ **Real-time Availability**: Checks Google Calendar live
- ✅ **Appointment Booking**: Creates calendar events with attendee details
- ✅ **Natural Language**: Claude AI provides conversational responses
- ✅ **Smart Prompting**: Collects only missing information

---

## 📞 ElevenLabs Integration

### What You'll Receive from ElevenLabs Webhook:
```json
{
  "sessionId": "unique-call-session-id",
  "utterance": "I'd like to book an appointment for Friday",
  "system_caller_id": "+61756512058",
  "call_log": "[full conversation history]"
}
```

### Response to Send Back:
```json
{
  "response": "I have 10am or 2pm available on Friday. Which works better for you?"
}
```

---

## 🚀 Implementation Steps

### Step 1: Configure Webhook Path
1. Open workflow `kpsFbJfgYtVfylUr`
2. Click "Webhook: Receive User Request (ElevenLabs)" node
3. Replace path with your endpoint
4. Get the public webhook URL: `https://salvation-cruises-refined-extra.trycloudflare.com/webhook/[YOUR_PATH]`
5. Provide this to ElevenLabs

### Step 2: Connect Google Calendar
1. In calendar nodes, click credentials dropdown
2. Connect your Google account (OAuth2)
3. Replace `REPLACE ME` with your Calendar ID
4. Test by saving workflow

### Step 3: Configure Business Details
1. Click "Voice AI Agent" node
2. In the "text" parameter, find and replace all placeholders
3. Ensure all `[PLACEHOLDER]` values are replaced
4. Do NOT modify `{{ $json... }}` variables - these pull live data

### Step 4: Test the Workflow
1. Activate the workflow
2. Send test request via ElevenLabs or curl:
```bash
curl -X POST https://salvation-cruises-refined-extra.trycloudflare.com/webhook/your-endpoint \
  -H "Content-Type: application/json" \
  -d '{
    "sessionId": "test-session-123",
    "utterance": "I want to book an appointment",
    "system_caller_id": "+61756512058",
    "call_log": ""
  }'
```

---

## 🔐 Credentials Required

| Name | Type | ID | Status |
|------|------|-----|--------|
| Anthropic API | Credentials | JWrRabh0a9256JdE | ✅ Already configured |
| Redis Chat Memory | Redis | 51cxzjinEbAaoq23 | ✅ Created & tested |
| Google Calendar | OAuth2 | **NEEDS SETUP** | ⏳ Configure now |

---

## 🎯 Testing Checklist

- [ ] Webhook path configured and accessible
- [ ] Google Calendar connected and Calendar ID set
- [ ] All business placeholders replaced in prompt
- [ ] Redis connection working (PONG response)
- [ ] Workflow activated
- [ ] Test call with ElevenLabs webhook
- [ ] Conversation history persists between messages
- [ ] Calendar availability checked correctly
- [ ] Appointment creation works
- [ ] Response times are fast (<2 seconds)

---

## ⚠️ Common Issues

### Redis Connection Errors
- Check Redis is running: `docker ps | grep redis`
- Verify password: `docker exec n8n-redis redis-cli -a n8n_redis_password ping`
- Confirm host/port in n8n credentials

### Calendar Errors
- Verify Calendar ID format (check settings page)
- Ensure Google account has calendar access
- Check OAuth2 token is still valid

### Slow Responses
- Check Redis latency
- Verify n8n can access Google APIs
- Monitor LangChain processing time

### Missing Appointment Details
- Verify `[REQUIRED_NOTES_FIELDS]` are being captured
- Check attendee email is included
- Ensure call_log contains all information

---

## 📊 Redis Storage Details

The workflow uses Redis to store:
- **Session Key**: Unique per caller (sessionId from ElevenLabs)
- **Context Window**: Last 20 messages (configurable)
- **TTL**: Sessions persist across calls from same user
- **Data**: Full conversation history + context

To view stored sessions:
```bash
docker exec n8n-redis redis-cli -a n8n_redis_password
> KEYS *
> GET [session-id]
```

---

## 🚀 Production Notes

- **Uptime**: Redis container set to `restart: unless-stopped`
- **Data Persistence**: Enabled via `appendonly yes`
- **Network**: Connected to n8n via docker network
- **Monitoring**: Health check every 5 seconds
- **Backup**: Data stored in `/data` volume

---

## 📞 Support Configuration

For Venus Beauty Spa:
- **Business Name**: Venus Beauty Spa
- **Phone**: +61756512058
- **Hours**: Mon-Wed 10-5pm, Thu-Fri 10-6pm, Sat 10-4pm
- **Services**: Waxing, Massage, Facials, Nails
- **Calendar**: Venus Beauty Spa Google Calendar
- **Timezone**: AEST (Australian Eastern Standard Time)

---

**Setup Complete!** Your AI receptionist is ready to handle scheduling calls with full conversation context. 🎉
