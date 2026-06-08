import telebot 
import time 
import requests
from telebot import types

# نجلب التوكن من المتغيرات التي وضعتها في الاستضافة
token = os.environ.get("TELEGRAM_BOT_TOKEN")

id = 609270531
ch = "s_wiw"
dv = "ess_9"
url = "http://de3.bot-hosting.net:21007"
bot = telebot.TeleBot(token)

def keyboard():
	markup = types.InlineKeyboardMarkup()
	cha = types.InlineKeyboardButton("CHANNEL", url=f"https://t.me/{ch}")
	dev = types.InlineKeyboardButton("DEV", url=f"https://t.me/{dv}")
	markup.add(cha, dev)
	return markup

def nanobanana2(message):
	prompt = message.text
	bot.send_chat_action(message.chat.id, "upload_photo")
	url2 = url + "/kilwa-img"
	try:
		res = requests.get(url2, params={"text": prompt})
		data = res.json()
		if data.get("status") in ["success", "Online"] or "live_statistics" in data:
			img_url = data["image_url"]
			img_res = requests.get(img_url, stream=True)
			bot.send_photo(
				message.chat.id,
				photo=img_res.content,
				caption=f"تم إنشاء الصورة:\n{prompt}"
			)
		else:
			bot.reply_to(message, "فشل إنشاء الصورة")
	except Exception as e:
		bot.reply_to(message, "حدث خطأ")
		bot.send_message(id, str(e))

def nanobanana(message):
	prompt = message.text
	bot.send_chat_action(message.chat.id, "upload_photo")
	urln = url + "/kilwa-nanobanana-pro"
	try:
		res = requests.get(urln, params={"text": prompt})
		data = res.json()
		if data.get("status") in ["success", "Online"] or "live_statistics" in data:
			img_url = data["image_url"]
			img_res = requests.get(img_url, stream=True)
			bot.send_photo(
				message.chat.id,
				photo=img_res.content,
				caption=f"تم إنشاء الصورة:\n{prompt}"
			)
		else:
			bot.reply_to(message, "فشل إنشاء الصورة")
	except Exception as e:
		bot.reply_to(message, "حدث خطأ")
		bot.send_message(id, str(e))

def gptimg2(message):
	prompt = message.text
	bot.send_chat_action(message.chat.id, "upload_photo")
	urlm = url + "/kilwa-gpt-img"
	try:
		res = requests.get(urlm, params={"text": prompt})
		data = res.json()
		if data.get("status") in ["success", "Online"] or "live_statistics" in data:
			img_url = data["image_url"]
			img_res = requests.get(img_url, stream=True)
			bot.send_photo(
				message.chat.id,
				photo=img_res.content,
				caption=f"تم إنشاء الصورة:\n{prompt}"
			)
		else:
			bot.reply_to(message, "فشل إنشاء الصورة")
	except Exception as e:
		bot.reply_to(message, "حدث خطأ")
		bot.send_message(id, str(e))

def edit_image(message):
	prompt = message.text
	bot.send_chat_action(message.chat.id, "upload_photo")
	url_edit = url + "/kilwa-edit"
	try:
		res = requests.get(url_edit, params={"img": edit_img_url, "text": prompt})
		data = res.json()
		if data.get("status") in ["success", "Online"]:
			img_url = data["image_url"]
			img_res = requests.get(img_url, stream=True)
			bot.send_photo(
				message.chat.id,
				photo=img_res.content,
				caption=f"تم تعديل الصورة:\n{prompt}"
			)
		else:
			bot.reply_to(message, "فشل تعديل الصورة")
	except Exception as e:
		bot.reply_to(message, "حدث خطأ")
		bot.send_message(id, str(e))

def blend_images(message):
	prompt = message.text
	bot.send_chat_action(message.chat.id, "upload_photo")
	url_blend = url + "/kilwa-blend"
	try:
		res = requests.get(url_blend, params={"img1": blend_img1_url, "img2": blend_img2_url, "text": prompt})
		data = res.json()
		if data.get("status") in ["success", "Online"]:
			img_url = data["image_url"]
			img_res = requests.get(img_url, stream=True)
			bot.send_photo(
				message.chat.id,
				photo=img_res.content,
				caption=f"تم دمج الصور:\n{prompt}"
			)
		else:
			bot.reply_to(message, "فشل دمج الصور")
	except Exception as e:
		bot.reply_to(message, "حدث خطأ")
		bot.send_message(id, str(e))

edit_img_url = ""
blend_img1_url = ""
blend_img2_url = ""

def get_direct_link(file_id):
	try:
		file_info = bot.get_file(file_id)
		file_url = f"https://api.telegram.org/file/bot{token}/{file_info.file_path}"
		return file_url
	except Exception as e:
		bot.send_message(id, str(e))
		return None

def wait_for_edit_image(message):
	global edit_img_url
	if message.photo:
		file_id = message.photo[-1].file_id
		edit_img_url = get_direct_link(file_id)
		if edit_img_url:
			msg = bot.send_message(message.chat.id, "تم استلام الصورة، أرسل الآن وصف التعديل (مثل: حولها إلى لوحة زيتية)")
			bot.register_next_step_handler(msg, edit_image)
		else:
			bot.reply_to(message, "فشل في الحصول على رابط الصورة")
	else:
		msg = bot.reply_to(message, "يرجى إرسال صورة صالحة")
		bot.register_next_step_handler(msg, wait_for_edit_image)

def wait_for_blend_image1(message):
	global blend_img1_url
	if message.photo:
		file_id = message.photo[-1].file_id
		blend_img1_url = get_direct_link(file_id)
		if blend_img1_url:
			msg = bot.send_message(message.chat.id, "تم استلام الصورة الأولى، أرسل الآن الصورة الثانية")
			bot.register_next_step_handler(msg, wait_for_blend_image2)
		else:
			bot.reply_to(message, "فشل في الحصول على رابط الصورة")
	else:
		msg = bot.reply_to(message, "يرجى إرسال صورة صالحة")
		bot.register_next_step_handler(msg, wait_for_blend_image1)

def wait_for_blend_image2(message):
	global blend_img2_url
	if message.photo:
		file_id = message.photo[-1].file_id
		blend_img2_url = get_direct_link(file_id)
		if blend_img2_url:
			msg = bot.send_message(message.chat.id, "تم استلام الصورتين، أرسل الآن وصف الدمج (مثل: ادمجهما بشكل إبداعي)")
			bot.register_next_step_handler(msg, blend_images)
		else:
			bot.reply_to(message, "فشل في الحصول على رابط الصورة")
	else:
		msg = bot.reply_to(message, "يرجى إرسال صورة صالحة")
		bot.register_next_step_handler(msg, wait_for_blend_image2)

def button():
	markup = types.InlineKeyboardMarkup()
	gemi = types.InlineKeyboardButton("جيميناي-GEMINI", callback_data="gem")
	nano = types.InlineKeyboardButton("Nano Banana Pro", callback_data="nanob")
	nano2 = types.InlineKeyboardButton("Nano Banana2", callback_data="nanob2")
	gpt2 = types.InlineKeyboardButton("GPT IMAGE2", callback_data="gpti2")
	edit = types.InlineKeyboardButton("Edit Photo - تعديل الصور", callback_data="edit_img")
	blend = types.InlineKeyboardButton("Blend Photo - دمج الصور", callback_data="blend_ph")
	cha = types.InlineKeyboardButton("CHANNEL", url=f"https://t.me/{ch}")
	dev = types.InlineKeyboardButton("DEV", url=f"https://t.me/{dv}")
	markup.add(gemi)
	markup.add(nano2, nano)
	markup.add(edit, gpt2)
	markup.add(blend)
	markup.add(cha, dev)
	return markup

@bot.message_handler(commands=["start"])
def hello(message):
	useri = message.from_user.id
	full_name = message.from_user.full_name
	photo = "https://i.top4top.io/p_37799uasn1.jpg"
	text = f'''
	<b>Hello my frindly (⁠.⁠ ⁠❛⁠ ⁠ᴗ⁠ ⁠❛⁠.⁠)⁩</b>
	------------------
	<b>Your name : <a href="tg://user?id={useri}">{full_name}</a></b>
	<b>Your Id : {useri}</b>
	<b>I am Ai Bot.</b>
	<b>Are you ready for creation?</b>
	<pre>
	#chat_bot
	print("KILWA AI BOT")</pre>'''
	bot.send_photo(message.chat.id,photo=photo, caption=text, reply_markup=button(),reply_to_message_id=message.message_id, parse_mode="HTML", has_spoiler=True)

@bot.callback_query_handler(func=lambda call:True)
def calls(call):
	if call.data == "gem":
		bot.send_message(call.message.chat.id, "يمكنك ارسال الرسائل مباشرة وسيقوم جيميناي بالرد عليك ")
		return
	elif call.data == "nanob":
		msg = bot.send_message(call.message.chat.id, "قم بارسال الوصف الان لانشاء الصورة ")
		bot.register_next_step_handler(msg, nanobanana)
		return
	elif call.data =="nanob2":
		msg = bot.send_message(call.message.chat.id, "ارسل الوصف لانشاء الصورة")
		bot.register_next_step_handler(msg, nanobanana2)
		return
	elif call.data =="gpti2":
		msg = bot.send_message(call.message.chat.id, "ارسل الوصف لانشاء الصورة")
		bot.register_next_step_handler(msg, gptimg2)
		return
	elif call.data == "edit_img":
		msg = bot.send_message(call.message.chat.id, "أرسل الصورة التي تريد تعديلها")
		bot.register_next_step_handler(msg, wait_for_edit_image)
		return
	elif call.data == "blend_ph":
		msg = bot.send_message(call.message.chat.id, "أرسل الصورة الأولى")
		bot.register_next_step_handler(msg, wait_for_blend_image1)
		return

@bot.message_handler(func=lambda message: True)
def gemini(message):
	text = message.text
	bot.send_chat_action(message.chat.id, 'typing')
	urlg = url+"/kilwa-chat"
	res = requests.get(urlg, params={"text":text})
	data = res.json()
	if data.get("status") in ["success", "Online"] or "live_statistics" in data:
		bot.reply_to(message, data["reply"])

bot.infinity_polling()
