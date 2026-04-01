#!/bin/bash
# OpenClaw VPS Deployment Script
# Run on a fresh Ubuntu 22.04 VPS

set -e

echo "🦾 OpenClaw VPS Setup"
echo "====================="

# Update system
echo "[1/6] Updating system packages..."
sudo apt-get update -qq && sudo apt-get upgrade -y -qq

# Install Python
echo "[2/6] Installing Python 3.11..."
sudo apt-get install -y python3.11 python3.11-pip python3-venv -qq

# Install Docker (optional, for containerized deployment)
echo "[3/6] Installing Docker..."
curl -fsSL https://get.docker.com | sh
sudo usermod -aG docker $USER

# Clone or copy OpenClaw
echo "[4/6] Setting up OpenClaw..."
mkdir -p /opt/openclaw
cp -r . /opt/openclaw/
cd /opt/openclaw

# Create virtualenv and install deps
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt --quiet

# Setup .env
if [ ! -f ".env" ]; then
    cp .env.example .env
    echo "[SETUP] Edit /opt/openclaw/.env with your API keys:"
    echo "        nano /opt/openclaw/.env"
fi

# Install systemd service
echo "[5/6] Installing systemd service..."
sudo cp scripts/openclaw.service /etc/systemd/system/
sudo sed -i "s|/usr/bin/python3|/opt/openclaw/venv/bin/python3|g" /etc/systemd/system/openclaw.service
sudo systemctl daemon-reload
sudo systemctl enable openclaw

echo "[6/6] Done!"
echo ""
echo "✅ OpenClaw installed at /opt/openclaw"
echo ""
echo "Next steps:"
echo "  1. Edit your config:  nano /opt/openclaw/.env"
echo "  2. Start the service: sudo systemctl start openclaw"
echo "  3. View logs:         sudo journalctl -u openclaw -f"
