# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a **complete Venus Beauty Spa implementation** - a production example of the AI Receptionist system configured specifically for a beauty services business. It demonstrates how to extend the base AI Receptionist with n8n automation workflows, Google Calendar integration, Redis conversation memory, and administrative configuration management.

Unlike the base `ai-receptionist` project (Express/Node-only), this example uses **n8n** as the automation and workflow engine, allowing for more complex business logic without code changes.

## Architecture

The system consists of multiple integrated components:

```
Incoming Call (Twilio)
    ↓
Cloudflare Tunnel
    ↓
n8n Workflows
    ├─ [1] AI Receptionist (Main) - Handles calls
    └─ [2] Admin Config Manager - Manages configuration
    ↓
┌───────────────────────────────────────┐
│ AI Receptionist Workflow Flow         │
├───────────────────────────────────────┤
│ 1. Webhook receives call from Twilio  │
│ 2. Load spa-config.json               │
│ 3. Build dynamic AI system prompt     │
│ 4. Query Redis for conversation history
│ 5. Call OpenAI GPT-4 or Claude AI     │
│ 6. Optional: Check/create Google Cal  │
│ 7. Send response back to Twilio       │
│ 8. Store conversation in Redis        │
└───────────────────────────────────────┘
```

## Core Components

### 1. n8n Workflow Engine
- **Purpose**: Orchestrates the AI receptionist logic without requiring code deployment
- **Location**: Docker container running on localhost:5678
- **Active Workflows**:
  - `AI Receptionist` (NDOiJy9hWkNGDrP0) - Handles incoming calls
  - `Admin Config Manager` (DEb1j2RG1JmNuLyO) - Manages configuration updates

### 2. Business Configuration
- **File**: `spa-config.json`
- **Contains**: Business name, phone, hours, all services with pricing, appointment settings
- **Usage**: Loaded on each call and dynamically injected into AI prompt
- **Edit for**: Services, pricing, hours, booking constraints

### 3. Redis Cache
- **Purpose**: Stores conversation history and session state across calls
- **Connection**: localhost:6379
- **Password**: n8n_redis_password
- **Data**: Last 20 messages per session (configurable)
- **TTL**: Sessions persist across calls from same number

### 4. Google Calendar Integration
- **Purpose**: Check real-time availability and create appointments
- **Three Calendar Nodes** in workflow:
  - Check Availability - Query available slots
  - Create Appointment - Book new appointments
  - Update Event - Modify existing bookings
- **Requires**: Calendar ID in each node (format: `xxxxx@group.calendar.google.com`)

### 5. Cloudflare Tunnel
- **Purpose**: Exposes n8n to the internet securely without opening ports
- **Domain**: `salvation-cruises-refined-extra.trycloudflare.com`
- **Webhook Paths**:
  - `/webhook/beauty-spa-webhook` - Main AI receptionist
  - `/webhook/admin/config` - Admin configuration API

### 6. Twilio Integration
- **Phone Number**: +61756512058 (Australian)
- **Webhook**: `https://salvation-cruises-refined-extra.trycloudflare.com/webhook/beauty-spa-webhook`
- **Method**: POST
- **Status**: Configured and active

## Key Implementation Details

### Configuration File (spa-config.json)

```json
{
  "businessName": "Venus Beauty Spa",
  "businessPhone": "+61756512058",
  "businessHours": {
    "monday": { "open": "10:00", "close": "17:00" },
    // ... other days
  },
  "services": {
    "Waxing": { ... },
    "Body Therapy": { ... },
    "Face Therapy": { ... },
    "Hands & Feet": { ... }
  },
  "appointmentSettings": {
    "minBookingNotice": 24,
    "maxBookingDaysAhead": 90,
    "confirmationMethod": "sms"
  }
}
```

### Workflow Integration Points

1. **Webhook Path**: "Webhook: Receive User Request" node receives call data
2. **Configuration Loading**: Reads `spa-config.json` into workflow context
3. **System Prompt Building**: Dynamically constructs AI prompt with current business hours and services
4. **Redis Operations**: Stores/retrieves conversation history per session ID
5. **Google Calendar**: Optional appointment booking and availability checks
6. **Response Formatting**: Returns JSON with AI response to Twilio

## Common Development Tasks

### Update Services or Pricing

Edit `spa-config.json`:
```json
"services": {
  "Waxing": {
    "Eyebrows Tidy": "$30",      // Change price
    "New Service": "$75"          // Add new service
  }
}
```

The AI will use updated information on the next call without workflow changes.

### Change Business Hours

Edit `spa-config.json` `businessHours` section:
```json
"businessHours": {
  "monday": { "open": "09:00", "close": "18:00" }
}
```

### Configure Appointment Settings

```json
"appointmentSettings": {
  "minBookingNotice": 48,        // Hours notice required
  "maxBookingDaysAhead": 60,     // How far ahead to book
  "confirmationMethod": "sms"    // or "email"
}
```

### Set Up Google Calendar Integration

1. In workflow, click calendar nodes (Check Availability, Create Appointment, Update Event)
2. Connect Google OAuth2 credentials
3. Replace `"REPLACE ME"` with actual Calendar ID
4. Calendar ID found in: Google Calendar Settings → Integrate calendar → Calendar ID

### Update AI Behavior

In n8n workflow "Voice AI Agent" node:
- Modify system prompt placeholders:
  - `[TIMEZONE]` - Current: AEST
  - `[APPOINTMENT_DURATION]` - Current: 60 minutes
  - `[SERVICE_TYPE]` - What to call the service
  - `[REQUIRED_FIELDS]` - Info to collect from customers

## Python Utility Scripts

### setup_elevenlabs.py
- Configures ElevenLabs voice API
- Sets voice ID and parameters
- Creates voice settings for TTS

### activate_workflow.py
- Activates workflows in n8n
- Validates configurations
- Tests connectivity

### verify_and_activate_workflow.py
- Validates all workflow nodes
- Checks credentials
- Performs health checks
- Activates workflow when ready

### update_workflow_params.py
- Modifies workflow configuration
- Updates business details without UI
- Sets environment variables

### create_github_repo.py
- Creates GitHub repository for backup
- Pushes configuration files
- Sets up version control

## Build and Run Commands

```bash
# Start n8n docker container
docker-compose up -d

# View n8n dashboard
# http://localhost:5678

# Check n8n logs
docker-compose logs -f n8n

# Access Redis
docker exec n8n-redis redis-cli -a n8n_redis_password

# Test webhook (with actual session data)
curl -X POST https://salvation-cruises-refined-extra.trycloudflare.com/webhook/beauty-spa-webhook \
  -H "Content-Type: application/json" \
  -d '{"sessionId":"test","utterance":"Hello","system_caller_id":"+61756512058"}'

# Query configuration
curl https://salvation-cruises-refined-extra.trycloudflare.com/webhook/admin/config

# Update configuration
curl -X POST https://salvation-cruises-refined-extra.trycloudflare.com/webhook/admin/config \
  -H "Content-Type: application/json" \
  -d '{"action":"update","data":{"businessName":"New Name"}}'
```

## Deployment Considerations

### Infrastructure
- **n8n**: Docker container `n8n:latest`
- **Redis**: Docker container for conversation memory
- **Cloudflare Tunnel**: Provides public HTTPS URL without port forwarding
- **Google Calendar**: Requires OAuth2 authentication
- **Twilio**: Phone number must be configured with webhook

### Required Credentials (in n8n)
- **OpenAI API Key** - For GPT-4 calls (or Anthropic for Claude)
- **Cloudflare Account** - For tunnel
- **Google OAuth2** - For calendar access
- **Twilio Account** - Already configured

### Session Management
- Conversations stored in Redis with sessionId as key
- Automatic cleanup: Sessions expire based on TTL
- Multi-turn conversations work across multiple calls from same number

## File Organization

```
example-spa-workflow/
├── spa-config.json                 ← Business config (edit this)
├── workflow.json                   ← Main AI Receptionist workflow
├── workflow_updated.json           ← Backup of updated workflow
├── ai-receptionist-workflow.json   ← Alternative workflow version
│
├── SETUP_COMPLETE.md               ← System status and endpoints
├── WORKFLOW_SETUP_GUIDE.md         ← Detailed configuration guide
├── ELEVENLABS_SETUP_GUIDE.md       ← Voice setup
├── WORKFLOW_WORKFLOW_GUIDE.md      ← Workflow explanation
│
├── setup_elevenlabs.py             ← Configure ElevenLabs
├── activate_workflow.py            ← Activate workflows
├── verify_and_activate_workflow.py ← Validation and setup
├── update_workflow_params.py       ← Update config programmatically
├── create_github_repo.py           ← Create GitHub backup
├── modify_workflow.py              ← Modify workflow nodes
├── update_calendar_id.py           ← Set Google Calendar ID
│
├── docker-compose.yml              ← n8n and Redis setup
├── redis-docker-compose.yml        ← Redis-only config
├── spa-config.json                 ← Business settings
└── venus-beauty-spa-receptionist/  ← Subdirectory (purpose TBD)
```

## Differences from Base ai-receptionist Project

| Aspect | Base Project | This Example |
|--------|--------------|-------------|
| **Framework** | Express.js (Node) | n8n (Workflow Engine) |
| **Configuration** | Hardcoded in server.js | JSON file (spa-config.json) |
| **Conversation Memory** | In-memory only | Redis (persists across calls) |
| **Appointment Booking** | Manual (not implemented) | Google Calendar integration |
| **Admin Updates** | Code changes required | API or JSON file edit |
| **Deployment** | npm install + deploy | Docker + Cloudflare Tunnel |
| **Scaling** | Single server | Distributed n8n system |

## Testing Checklist

- [ ] Redis connection active and accessible
- [ ] Google Calendar connected with valid Calendar ID
- [ ] All workflow placeholders replaced with real values
- [ ] Twilio webhook configured correctly
- [ ] Cloudflare tunnel running and accessible
- [ ] Test call to +61756512058 completes successfully
- [ ] Conversation history persists in Redis across multiple messages
- [ ] Appointment availability queries return correct times
- [ ] API endpoints accessible and responding

## Future Enhancements

Based on TODO items in SETUP_COMPLETE.md:
- Full Admin GUI for visual configuration management
- SMS appointment confirmations
- Email confirmations
- Call analytics and reporting dashboard
- Advanced voice handling with proper TwiML routing
- Multi-language support
- Sentiment analysis on calls
- Integration with CRM systems

## Quick Reference

**Call the System**: +61756512058
**Modify Config**: Edit `spa-config.json` (changes apply immediately on next call)
**Update Workflow**: Use Python scripts or n8n UI
**Admin API**: POST to `/webhook/admin/config` with JSON body
**n8n Dashboard**: http://localhost:5678
**Redis Access**: `docker exec n8n-redis redis-cli -a n8n_redis_password`
**Tunnel Status**: https://salvation-cruises-refined-extra.trycloudflare.com
**Region**: 🇦🇺 Sydney, Australia
