# WhatsApp Integration

OpenClaw connects to WhatsApp via a local Node.js bridge using `whatsapp-web.js`. This keeps everything on your machine — no third-party WhatsApp API, no monthly fees.

## Setup

### 1. Install Node.js dependencies

```bash
cd integrations/whatsapp
npm install
```

### 2. Start the bridge

```bash
node bridge.js
```

On first run, a QR code will appear in the terminal. Scan it with your WhatsApp phone app (**Linked Devices → Link a Device**).

The session is saved locally — you won't need to scan again after the first time.

### 3. OpenClaw connects automatically

Once the bridge is running on `http://localhost:3001`, OpenClaw's Python backend connects to it and routes messages through the agent runtime.

## How it works

```
WhatsApp App (Phone)
       ↕  (WhatsApp Web protocol)
bridge.js (Node.js, port 3001)
       ↕  (HTTP)
main.py (OpenClaw Python runtime)
       ↕
LLM Provider (Anthropic / Kimi / Ollama)
```

## Configuration

In your `.env`:

```
WHATSAPP_BRIDGE_URL=http://localhost:3001
WHATSAPP_ALLOWED_NUMBERS=+923001234567,+923009876543  # comma-separated, leave blank for all
```

## Notes

- WhatsApp must remain logged in on your phone
- The bridge uses a headless Chromium instance via Puppeteer
- Messages in groups are only responded to when the bot is mentioned
