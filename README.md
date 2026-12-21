# Dobot — Telegram Panel Bot untuk SCT VPN

Bot Telegram untuk manage akun VPN (SSH/VMESS/VLESS/Trojan) lewat chat.

## Install (di VPS yang sudah terpasang SCT script)
```
wget -q https://raw.githubusercontent.com/ahmadjagur46-beep/dobot/main/install.sh && bash install.sh
```

Script akan minta:
1. Bot Token (dari @BotFather)
2. ID Telegram admin (angka)
3. Domain VPS

## Struktur
- `kyt/` — framework Telethon (package utama)
- `kyt/var.txt` — config (BOT_TOKEN, ADMIN, DOMAIN)
- `kyt/shell/bot/` — shell handler untuk command bot

Jalan sebagai systemd service `dobot`.
