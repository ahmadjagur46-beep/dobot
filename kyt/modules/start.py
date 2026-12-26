from kyt import *

_LAST={}
async def _rp(event,msg,**kw):
	ch=event.chat_id
	try:
		await event.delete()
	except:
		pass
	try:
		_m=_LAST.get(ch)
		if _m:
			await _m.delete()
	except:
		pass
	try:
		async for _x in bot.iter_messages(ch,limit=4):
			if _x.out:
				await _x.delete()
	except:
		pass
	if 'buttons' not in kw or not kw.get('buttons'):
		kw['buttons']=[[Button.inline("‹ Main Menu ›","menu")]]
	r=await event.respond(msg,**kw)
	try:
		_LAST[event.chat_id]=r
	except:
		pass
	return r


@bot.on(events.NewMessage(pattern=r"(?:.start|/start)$"))
@bot.on(events.CallbackQuery(data=b'start'))
async def start(event):
	inline = [
[Button.inline("PANEL CREATE ACCOUNT","menu")]
]
	sender = await event.get_sender()
	val = valid(str(sender.id))
	if val == "false":
		try:
			await event.answer("Akses Ditolak", alert=True)
		except:
			await event.reply("Akses Ditolak")
	elif val == "true":
		sh = f' cat /etc/ssh/.ssh.db | grep "###" | wc -l'
		ssh = subprocess.check_output(sh, shell=True).decode("ascii")
		vm = f' cat /etc/vmess/.vmess.db | grep "###" | wc -l'
		vms = subprocess.check_output(vm, shell=True).decode("ascii")
		vl = f' cat /etc/vless/.vless.db | grep "###" | wc -l'
		vls = subprocess.check_output(vl, shell=True).decode("ascii")
		tr = f' cat /etc/trojan/.trojan.db | grep "###" | wc -l'
		trj = subprocess.check_output(tr, shell=True).decode("ascii")
		sdss = f" cat /etc/os-release | grep -w PRETTY_NAME | head -n1 | sed 's/=//g' | sed 's/PRETTY_NAME//g'"
		namaos = subprocess.check_output(sdss, shell=True).decode("ascii")
		ipvps = f" curl -s ipv4.icanhazip.com"
		ipsaya = subprocess.check_output(ipvps, shell=True).decode("ascii")
		citsy = f" cat /etc/xray/city"
		city = subprocess.check_output(citsy, shell=True).decode("ascii")

		msg = f"""
╔═════════════════════╗
║  🔥 𝕁𝔸𝔾𝕌ℝ 𝕍ℙℕ ℙℝ𝕆 🔥  ║
╚═════════════════════╝
» 💻 𝕊𝕐𝕊𝕋𝔼𝕄 : {namaos.strip().replace('"','')}
» 🌏 𝕃𝕆ℂ : {city.strip()} 🇸🇬
» 🌐 𝔻𝕆𝕄𝔸𝕀ℕ : {DOMAIN}
» 📶 𝕀ℙ : {ipsaya.strip()}
───────────────────────
 💨 𝔽𝕌𝕃𝕃 𝕊ℙ𝔼𝔼𝔻 • ℕ𝕆 𝕃𝕀𝕄𝕀𝕋
      🤖 » @jagurcel_bot
"""
		x = await event.edit(msg,buttons=inline)
		if not x:
			await event.reply(msg,buttons=inline)



