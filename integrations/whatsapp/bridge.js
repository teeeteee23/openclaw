/**
 * OpenClaw WhatsApp Bridge
 * Connects WhatsApp Web to the OpenClaw Python runtime via HTTP.
 */

const { Client, LocalAuth } = require("whatsapp-web.js");
const qrcode = require("qrcode-terminal");
const express = require("express");
const axios = require("axios");

const OPENCLAW_URL = process.env.OPENCLAW_URL || "http://localhost:5005";
const BRIDGE_PORT = parseInt(process.env.WHATSAPP_BRIDGE_PORT || "3001");
const ALLOWED_NUMBERS = (process.env.WHATSAPP_ALLOWED_NUMBERS || "")
  .split(",")
  .map((n) => n.trim())
  .filter(Boolean);

// Express app for receiving outgoing messages from Python
const app = express();
app.use(express.json());

// WhatsApp client
const client = new Client({
  authStrategy: new LocalAuth({ dataPath: ".wwebjs_auth" }),
  puppeteer: { args: ["--no-sandbox", "--disable-setuid-sandbox"] },
});

client.on("qr", (qr) => {
  console.log("\n[WhatsApp] Scan this QR code with your phone:\n");
  qrcode.generate(qr, { small: true });
});

client.on("ready", () => {
  console.log("[WhatsApp] ✅ Connected and ready.");
});

client.on("disconnected", (reason) => {
  console.log(`[WhatsApp] Disconnected: ${reason}. Restarting...`);
  client.initialize();
});

client.on("message", async (msg) => {
  if (msg.fromMe) return;

  const contact = await msg.getContact();
  const number = contact.number;
  const name = contact.pushname || contact.name || number;
  const text = msg.body;

  // Check allowlist
  if (ALLOWED_NUMBERS.length > 0 && !ALLOWED_NUMBERS.includes(`+${number}`)) {
    console.log(`[WhatsApp] Ignored message from unlisted number: ${number}`);
    return;
  }

  console.log(`[WhatsApp] Message from ${name} (${number}): ${text.substring(0, 60)}`);

  try {
    const response = await axios.post(`${OPENCLAW_URL}/message`, {
      user_id: number,
      message: text,
      platform: "whatsapp",
      username: name,
    });

    const reply = response.data.reply;
    if (reply) {
      await msg.reply(reply);
    }
  } catch (err) {
    console.error(`[WhatsApp] Failed to get response from OpenClaw: ${err.message}`);
  }
});

// Endpoint for Python to send outgoing messages
app.post("/send", async (req, res) => {
  const { number, message } = req.body;
  try {
    const chatId = `${number}@c.us`;
    await client.sendMessage(chatId, message);
    res.json({ status: "sent" });
  } catch (err) {
    res.status(500).json({ error: err.message });
  }
});

app.get("/status", (req, res) => {
  res.json({ status: client.info ? "connected" : "disconnected" });
});

app.listen(BRIDGE_PORT, () => {
  console.log(`[WhatsApp Bridge] HTTP server on port ${BRIDGE_PORT}`);
});

client.initialize();
