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



@bot.on(events.CallbackQuery(data=b'add7-ip'))
async def add_ip(event):
	async def add_ip_(event):
		ox2 = "VIP"
		ox = requests.get(f"https://ipv4.icanhazip.com").text.strip()
		bo = subprocess.check_output(bz, shell=True).decode("ascii").strip()
		if not ox2 != bo:
			async with bot.conversation(chat) as exp:
				await _rp(event,f"""
**👉 Input New IP VPS:**
/cancel Kembali KeMENU
""")
				exp = exp.wait_event(events.NewMessage(incoming=True, from_users=sender.id))
				exp = (await exp).raw_text
			per = "/cancel"
			if exp == per:
				await _rp(event,f"""
**» CANCEL**
""",buttons=[[Button.inline("‹ Main Menu ›","admin")]])
			else:
				async with bot.conversation(chat) as pw1:
					await _rp(event,f"""
**👉 Input Nama IP VPS:**
""")
					pw1 = pw1.wait_event(events.NewMessage(incoming=True, from_users=sender.id))
					pw1 = (await pw1).raw_text
				async with bot.conversation(chat) as pw:
					await _rp(event,f"""
**👉 Input Your Expired (day) :**
""")
					pw = pw.wait_event(events.NewMessage(incoming=True, from_users=sender.id))
					pw = (await pw).raw_text
				async with bot.conversation(chat) as exp2:
					await _rp(event,"**Choose your Choice**",buttons=[
[Button.inline("👉 ADMIN","1"),
Button.inline("👉 NORMAL ","2")]])
					exp2 = exp2.wait_event(events.CallbackQuery)
					exp2 = (await exp2).data.decode("ascii")
				per2 = "1"
				if exp2 == per2:
					async with bot.conversation(chat) as key:
						await _rp(event,f"""
**👉 Input Total Key Admin :**
""")
						key = key.wait_event(events.NewMessage(incoming=True, from_users=sender.id))
						key = (await key).raw_text
					cmd = f'printf "%s\n" "1" "{exp}" "{pw1}" "{pw}" "{exp2}" "{key}" | m-ip | sleep 9 | exit'
					subprocess.check_output(cmd, shell=True).decode("utf-8")
					await event.edit(f"""
**» SUCCES CREATE**
**» DONE**
""",buttons=[[Button.inline("‹ Main Menu ›","admin")]])

				else:
					cmd = f'printf "%s\n" "1" "{exp}" "{pw1}" "{pw}" "{exp2}" | m-ip | sleep 9 | exit'
					subprocess.check_output(cmd, shell=True).decode("utf-8")
					await event.edit(f"""
**» SUCCES CREATE**
**» DONE**
""",buttons=[[Button.inline("‹ Main Menu ›","admin")]])
		else:
			async with bot.conversation(chat) as user:
				await _rp(event,f"""
**👉 Input Your IP :**
/cancel Kembali KeMENU
""")
				user = user.wait_event(events.NewMessage(incoming=True, from_users=sender.id))
				user = (await user).raw_text
			per = "/cancel"
			if user == per:
				await _rp(event,f"""
**» CANCEL**
""",buttons=[[Button.inline("‹ Main Menu ›","admin")]])
			else:
				async with bot.conversation(chat) as exp:
					await _rp(event,f"""
**👉 Input Your Name :**
""")
					exp = exp.wait_event(events.NewMessage(incoming=True, from_users=sender.id))
					exp = (await exp).raw_text
				async with bot.conversation(chat) as pw:
					await _rp(event,f"""
**👉 Input Your Expired (day) :**
Max 30 Day
""")
					pw = pw.wait_event(events.NewMessage(incoming=True, from_users=sender.id))
					pw = (await pw).raw_text
				cmd = f'printf "%s\n" "1" "{user}" "{exp}" "{pw}" | m-ip | sleep 9 | exit'
				subprocess.check_output(cmd, shell=True).decode("utf-8")
				await event.edit(f"""
**» SUCCES CREATE**
**» DONE**
""",buttons=[[Button.inline("‹ Main Menu ›","admin")]])
	chat = event.chat_id
	sender = await event.get_sender()
	a = valid(str(sender.id))
	if a == "true":
		await add_ip_(event)
	else:
		await event.answer("Akses Ditolak",alert=True)

@bot.on(events.CallbackQuery(data=b'change7-ip'))
async def change_ip(event):
	async def change_ip_(event):
		async with bot.conversation(chat) as user:
			await _rp(event,f"""
**👉 Input Your IP old :**
/cancel Kembali KeMENU
""")
			user = user.wait_event(events.NewMessage(incoming=True, from_users=sender.id))
			user = (await user).raw_text
		per = "/cancel"
		if user == per:
			await _rp(event,f"""
**» CANCEL**
""",buttons=[[Button.inline("‹ Main Menu ›","admin")]])
		else:
			async with bot.conversation(chat) as exp:
				await _rp(event,f"""
**👉 Input Your IP new :**
""")
				exp = exp.wait_event(events.NewMessage(incoming=True, from_users=sender.id))
				exp = (await exp).raw_text
			cmd = f'printf "%s\n" "7" "{user}" "{exp}" | m-ip | sleep 9 | exit'
			subprocess.check_output(cmd, shell=True).decode("utf-8")
			await event.edit(f"""
**» SUCCES CREATE**
**» DONE**
""",buttons=[[Button.inline("‹ Main Menu ›","admin")]])
	chat = event.chat_id
	sender = await event.get_sender()
	a = valid(str(sender.id))
	if a == "true":
		await change_ip_(event)
	else:
		await event.answer("Akses Ditolak",alert=True)

@bot.on(events.CallbackQuery(data=b'renew7-ip'))
async def renew_ip(event):
	async def renew_ip_(event):
		async with bot.conversation(chat) as user:
			await _rp(event,f"""
**👉 Input Your IP to Renew :**
/cancel Kembali KeMENU
""")
			user = user.wait_event(events.NewMessage(incoming=True, from_users=sender.id))
			user = (await user).raw_text
		per = "/cancel"
		if user == per:
			await _rp(event,f"""
**» CANCEL**
""",buttons=[[Button.inline("‹ Main Menu ›","admin")]])
		else:
			async with bot.conversation(chat) as exp:
				await _rp(event,f"""
**👉 Input Your Expired (day) :**
Max 30 Day
""")
				exp = exp.wait_event(events.NewMessage(incoming=True, from_users=sender.id))
				exp = (await exp).raw_text
			cmd = f'printf "%s\n" "5" "{user}" "{exp}" | m-ip | sleep 9 | exit'
			subprocess.check_output(cmd, shell=True).decode("utf-8")
			await event.edit(f"""
**» SUCCES CREATE**
**» DONE**
""",buttons=[[Button.inline("‹ Main Menu ›","admin")]])
	chat = event.chat_id
	sender = await event.get_sender()
	a = valid(str(sender.id))
	if a == "true":
		await renew_ip_(event)
	else:
		await event.answer("Akses Ditolak",alert=True)
		
@bot.on(events.CallbackQuery(data=b'delete7-ip'))
async def delete_ip(event):
	async def delete_ip_(event):
		async with bot.conversation(chat) as user:
			await _rp(event,f"""
**👉 Input Your IP to Delete :**
/cancel Kembali KeMENU
""")
			user = user.wait_event(events.NewMessage(incoming=True, from_users=sender.id))
			user = (await user).raw_text
		per = "/cancel"
		if user == per:
			await _rp(event,f"""
**» CANCEL**
""",buttons=[[Button.inline("‹ Main Menu ›","admin")]])
		else:
			cmd = f'printf "%s\n" "3" "{user}" | m-ip | sleep 9 | exit'
			subprocess.check_output(cmd, shell=True).decode("utf-8")
			await event.edit(f"""
**» SUCCES CREATE**
**» DONE**
""",buttons=[[Button.inline("‹ Main Menu ›","admin")]])
	chat = event.chat_id
	sender = await event.get_sender()
	a = valid(str(sender.id))
	if a == "true":
		await delete_ip_(event)
	else:
		await event.answer("Akses Ditolak",alert=True)


@bot.on(events.CallbackQuery(data=b'add7-key2'))
async def add_key(event):
	async def add_key_(event):
		ox2 = "VIP"
		ox = requests.get(f"https://ipv4.icanhazip.com").text.strip()
		
		bo = subprocess.check_output(bz, shell=True).decode("ascii").strip()
		if not ox2 != bo:
			async with bot.conversation(chat) as exp:
				await _rp(event,f"""
**👉 Input Name Admin Jangan Spasi:**
/cancel Kembali KeMENU
""")
				exp = exp.wait_event(events.NewMessage(incoming=True, from_users=sender.id))
				exp = (await exp).raw_text
			per = "/cancel"
			if exp == per:
				await _rp(event,f"""
**» CANCEL**
""",buttons=[[Button.inline("‹ Main Menu ›","admin")]])
			else:
				async with bot.conversation(chat) as pw1:
					await _rp(event,f"""
**👉 Input Total Create Key:**
""")
					pw1 = pw1.wait_event(events.NewMessage(incoming=True, from_users=sender.id))
					pw1 = (await pw1).raw_text
				async with bot.conversation(chat) as pw:
					await _rp(event,f"""
**👉 Input Your Expired (day) :**
""")
					pw = pw.wait_event(events.NewMessage(incoming=True, from_users=sender.id))
					pw = (await pw).raw_text
				async with bot.conversation(chat) as exp2:
					await _rp(event,"**Choose your Choice**",buttons=[
[Button.inline("👉 ADMIN","1"),
Button.inline("👉 NORMAL ","2")]])
					exp2 = exp2.wait_event(events.CallbackQuery)
					exp2 = (await exp2).data.decode("ascii")
				per2 = "1"
				if exp2 == per2:
					async with bot.conversation(chat) as key:
						await _rp(event,f"""
**👉 Input Total Key Admin :**
""")
						key = key.wait_event(events.NewMessage(incoming=True, from_users=sender.id))
						key = (await key).raw_text
					cmd = f'printf "%s\n" "2" "{exp}" "{pw1}" "{pw}" "{exp2}" "{key}" | m-ip | sleep 9 | exit'
					subprocess.check_output(cmd, shell=True).decode("utf-8")
					await event.edit(f"""
**» SUCCES CREATE**
**» DONE**
""",buttons=[[Button.inline("‹ Main Menu ›","admin")]])
				else:
					cmd = f'printf "%s\n" "2" "{exp}" "{pw1}" "{pw}" "{exp2}" | m-ip | sleep 9 | exit'
					subprocess.check_output(cmd, shell=True).decode("utf-8")
					await event.edit(f"""
**» SUCCES CREATE**
**» DONE**
""",buttons=[[Button.inline("‹ Main Menu ›","admin")]])
		else:
			async with bot.conversation(chat) as exp:
				await _rp(event,f"""
**👉 Input Total Create Key :**
/cancel Kembali KeMENU
""")
				exp = exp.wait_event(events.NewMessage(incoming=True, from_users=sender.id))
				exp = (await exp).raw_text
			per = "/cancel"
			if exp == per:
				await _rp(event,f"""
**» CANCEL**
""",buttons=[[Button.inline("‹ Main Menu ›","admin")]])
			else:
				async with bot.conversation(chat) as pw:
					await _rp(event,f"""
**👉 Input Your Expired (day) :**
Max 30 Day
""")
					pw = pw.wait_event(events.NewMessage(incoming=True, from_users=sender.id))
					pw = (await pw).raw_text
				cmd = f'printf "%s\n" "2" "{exp}" "{pw}" | m-ip | sleep 9 | exit'
				subprocess.check_output(cmd, shell=True).decode("utf-8")
				await event.edit(f"""
**» SUCCES CREATE**
**» DONE**
""",buttons=[[Button.inline("‹ Main Menu ›","admin")]])
	chat = event.chat_id
	sender = await event.get_sender()
	a = valid(str(sender.id))
	if a == "true":
		await add_key_(event)
	else:
		await event.answer("Akses Ditolak",alert=True)
		

@bot.on(events.NewMessage(pattern=r"(?:.admin|/admin)$"))
@bot.on(events.CallbackQuery(data=b'admin'))
async def start(event):
	inline = [
[Button.inline("ADD IP","add7-ip"),
Button.inline("CHANGE IP","change7-ip")],
[Button.inline("RENEW IP","renew7-ip"),
Button.inline("DELETE IP","delete7-ip")],
[Button.inline("KEY GENERATOR","add7-key2")]]
	ox2 = "ON"
	ox = requests.get(f"https://ipv4.icanhazip.com").text.strip()
	bo = subprocess.check_output(bz, shell=True).decode("ascii").strip()
	if not ox2 != bo:
		sender = await event.get_sender()
		val = valid(str(sender.id))
		if val == "false":
			try:
				await event.answer("Akses Ditolak", alert=True)
			except:
				await event.reply("Akses Ditolak")
		elif val == "true":
			sdss = f" cat /etc/os-release | grep -w PRETTY_NAME | head -n1 | sed 's/=//g' | sed 's/PRETTY_NAME//g'"
			namaos = subprocess.check_output(sdss, shell=True).decode("ascii")
			ipvps = f" curl -s ipv4.icanhazip.com"
			ipsaya = subprocess.check_output(ipvps, shell=True).decode("ascii")
			citsy = f" cat /etc/xray/city"
			city = subprocess.check_output(citsy, shell=True).decode("ascii")

			msg = f"""
━━━━━━━━━━━━━━━━━━━━━━━ 
**🔥 PANEL REGIST MENU 🔥**
━━━━━━━━━━━━━━━━━━━━━━━ 
⚡ **» OS     :** `{namaos.strip().replace('"','')}`
⚡ **» CITY :** `{city.strip()}`
⚡ **» DOMAIN :** `{DOMAIN}`
⚡ **» IP VPS :** `{ipsaya.strip()}`
━━━━━━━━━━━━━━━━━━━━━━━
"""
			x = await event.edit(msg,buttons=inline)
			if not x:
				await event.reply(msg,buttons=inline)
	else:
		await _rp(event,f"**Your Not Admin Chat @jagurcel_bot For buy Key**")


