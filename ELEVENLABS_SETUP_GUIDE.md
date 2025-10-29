# ElevenLabs Setup Guide for Venus Beauty Spa

## Account: bencoote@gmail.com
## API Key: sk_558f94073660370203144092e9ad05a117b5b75153bf8aee

---

## Step 1: Create the Agent

1. Go to **https://elevenlabs.io**
2. Log in with **bencoote@gmail.com**
3. In left sidebar, click **"Agents"**
4. Click **"+ Create Agent"** button
5. Fill in the details:
   - **Agent Name**: `Venus Beauty Spa AI Receptionist`
   - **Voice**: Select a professional female voice (e.g., "Nova" or "Bella")
   - **Language**: English
6. Click **"Create Agent"**

---

## Step 2: Configure the Agent Settings

Once the agent is created:

1. Click on your agent to open it
2. Go to **"Configuration"** or **"Settings"** tab
3. Under **Conversation Settings**:
   - **System Prompt** (optional, but helpful):
     ```
     You are a professional AI receptionist for Venus Beauty Spa in Sydney, Australia.
     You help customers book appointments for beauty treatments including:
     - Waxing services
     - Body therapy (massage, hot stone, aromatherapy)
     - Face therapy (facials, lifts, microdermabrasion)
     - Hands & feet (manicure, pedicure, gel polish)

     Business hours:
     - Monday to Wednesday: 10am - 5pm
     - Thursday to Friday: 10am - 6pm
     - Saturday: 10am - 4pm
     - Sunday: CLOSED

     Always be friendly, professional, and concise. Confirm all booking details.
     ```

4. Look for **"Webhook Configuration"** or **"Server URL"** section
5. Enter the webhook URL:
   ```
   https://salvation-cruises-refined-extra.trycloudflare.com/webhook/beauty-spa-receptionist
   ```
6. Set method to: **POST**
7. **Save** all settings

---

## Step 3: Connect Your Phone Number

### Option A: If you already have a Twilio number configured

1. In the agent settings, look for **"Phone Numbers"** section
2. Click **"Connect Phone Number"**
3. Select **"Twilio"** as the provider
4. You may need to authenticate with Twilio again:
   - Account SID: (from your Twilio console)
   - Auth Token: (from your Twilio console)
5. Select your phone number: **+61756512058**
6. Link it to **Venus Beauty Spa AI Receptionist** agent
7. **Save**

### Option B: Complete Setup in Twilio

If you need to configure from Twilio side:

1. Go to **Twilio Console**: https://www.twilio.com/console
2. Go to **Phone Numbers** > **Active Numbers**
3. Click on **+61756512058**
4. Under **Voice & Fax**:
   - **Configure with**: ElevenLabs Webhook
   - **Webhook URL**: `https://salvation-cruises-refined-extra.trycloudflare.com/webhook/beauty-spa-receptionist`
   - **When a call comes in**: Send to your webhook
5. **Save**

---

## Step 4: Test the Setup

Once everything is configured:

1. **Call your number**: +61756512058
2. ElevenLabs will route the call to your n8n webhook
3. Claude AI will respond with a greeting and booking options
4. Try asking to:
   - "I'd like to book a massage appointment"
   - "What services do you offer?"
   - "What are your hours?"

---

## System Flow

```
Customer calls +61756512058
    ↓
Twilio receives call
    ↓
ElevenLabs agent processes call
    ↓
ElevenLabs sends to webhook:
https://salvation-cruises-refined-extra.trycloudflare.com/webhook/beauty-spa-receptionist
    ↓
n8n workflow receives request
    ↓
Claude 3.5 Sonnet processes with context from Redis
    ↓
Claude checks Google Calendar for availability
    ↓
Claude creates appointments in BotPhone calendar
    ↓
Response sent back to ElevenLabs
    ↓
Caller hears response
```

---

## Configuration Summary

| Setting | Value |
|---------|-------|
| **Agent Name** | Venus Beauty Spa AI Receptionist |
| **Webhook URL** | https://salvation-cruises-refined-extra.trycloudflare.com/webhook/beauty-spa-receptionist |
| **Phone Number** | +61756512058 |
| **AI Model** | Claude 3.5 Sonnet (via n8n) |
| **Calendar** | BotPhone (f95c6d6399b3719e54146d2a800f37df815be9881ca03f81bfae5b5e3031a8ad@group.calendar.google.com) |
| **Voice** | Nova (Female) |
| **Timezone** | AEST |
| **Hours** | Mon-Wed 10-5pm, Thu-Fri 10-6pm, Sat 10-4pm, Sun Closed |

---

## Troubleshooting

**Issue**: Calls don't connect
- Check webhook URL is exactly correct
- Verify n8n workflow is ACTIVE
- Check Redis is running: `docker ps | grep redis`

**Issue**: Calendar not showing availability
- Verify Google Calendar is connected in n8n
- Check Calendar ID is correct in workflow nodes
- Test calendar access in Google Calendar settings

**Issue**: No response from AI
- Check n8n logs for errors
- Verify Claude API key is active
- Test webhook manually:
  ```bash
  curl -X POST https://salvation-cruises-refined-extra.trycloudflare.com/webhook/beauty-spa-receptionist \
    -H "Content-Type: application/json" \
    -d '{"sessionId":"test","utterance":"Hello","system_caller_id":"+61756512058","call_log":""}'
  ```

---

## Next Steps After Setup

1. Make a test call to verify everything works
2. Check Redis for conversation history
3. Verify appointments are being created in Google Calendar
4. Monitor and adjust the system as needed
