#!/bin/bash
clear
echo "=== INSTALL DOBOT (JAGUR VPN PANEL) ==="
apt update -y
apt install python3 python3-pip git screen -y
apt-get install libjpeg-dev zlib1g-dev -y

if [ ! -d "/etc/dobot/.git" ]; then
  git clone https://github.com/ahmadjagur46-beep/dobot.git /etc/dobot
fi
cd /etc/dobot
pip3 install --break-system-packages --ignore-installed -r requirements.txt

read -e -p "[*] Input Bot Token (dari @BotFather): " bottoken
read -e -p "[*] Input ID Telegram admin (angka): " admin
read -e -p "[*] Input Domain VPS: " domain

cat > /etc/dobot/kyt/var.txt <<END
BOT_TOKEN = "${bottoken}"
ADMIN = "${admin}"
DOMAIN = "${domain}"
END

cat > /etc/systemd/system/dobot.service <<END
[Unit]
Description=Dobot VPN Panel Bot
After=network.target

[Service]
WorkingDirectory=/etc/dobot
ExecStart=/usr/bin/python3 -m kyt
Restart=always
RestartSec=3

[Install]
WantedBy=multi-user.target
END

# hapus session lama biar gak konflik Telethon
rm -f /etc/dobot/*.session /etc/dobot/*.session-journal
rm -rf /etc/dobot/kyt/modules/__pycache__

systemctl daemon-reload
systemctl enable dobot
systemctl restart dobot
sleep 3
if systemctl is-active --quiet dobot; then
  echo "[OK] dobot AKTIF - cek bot di Telegram"
else
  echo "[!] dobot gagal start - cek: journalctl -u dobot -n 20"
fi
