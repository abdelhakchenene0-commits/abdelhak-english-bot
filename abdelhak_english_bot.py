#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🤖 بوت تيليجرام - ABDELHAK ENGLISH
تعلم الإنجليزية A1→C2 | كوينز 💰 | دفع CCP/BPost 💳 | إحالة 👥
محتوى حلال 100% - خالٍ من الموسيقى

🔧 التشغيل:
    pip install python-telegram-bot
    python abdelhak_english_bot.py
"""

import json, os, random, string, logging
from datetime import datetime
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application, CommandHandler, CallbackQueryHandler,
    ConversationHandler, ContextTypes, MessageHandler, filters
)

# ═══════════════════════════════════════════════════════
# 🔧 الإعدادات - تم التعديل
# ═══════════════════════════════════════════════════════
TOKEN = "8666018769:AAFXLel1HITRaD4V1RejEu3E-GVni0aEq4o"
ADMIN_ID = 5161714190
CHANNEL_USERNAME = "@ABDELHAKENGLISH"
CCP_NUMBER = "00799999004436857030"

# ═══════════════════════════════════════════════════════
# 💰 الأسعار
# ═══════════════════════════════════════════════════════
PACKAGES = {
    "coins_100":  {"price": 100,  "coins": 100,  "name": "💰 100 كوينز"},
    "coins_300":  {"price": 300,  "coins": 300,  "name": "💰 300 كوينز"},
    "coins_500":  {"price": 500,  "coins": 500,  "name": "💰 500 كوينز"},
    "coins_1000": {"price": 1000, "coins": 1000, "name": "💰 1000 كوينز"},
    "level_a1":   {"price": 300,  "coins": 300,  "name": "📗 A1→A2"},
    "level_a2":   {"price": 300,  "coins": 300,  "name": "📘 A2→B1"},
    "level_b1":   {"price": 400,  "coins": 400,  "name": "📙 B1→B2"},
    "level_b2":   {"price": 400,  "coins": 400,  "name": "📕 B2→C1"},
    "level_c1":   {"price": 500,  "coins": 500,  "name": "📓 C1→C2"},
    "all_levels": {"price": 2000, "coins": 2000, "name": "🌟 كل المستويات"},
}

REF_NEW = 50
REF_OLD = 30
CHAN_COIN = 20

# ═══════════════════════════════════════════════════════
# 📁 قاعدة البيانات
# ═══════════════════════════════════════════════════════
DATA_DIR = "bot_data"
os.makedirs(DATA_DIR, exist_ok=True)
USERS_FILE = os.path.join(DATA_DIR, "users.json")
PAYS_FILE = os.path.join(DATA_DIR, "payments.json")

logging.basicConfig(format="%(asctime)s - %(levelname)s - %(message)s", level=logging.INFO)
logger = logging.getLogger(__name__)

def load_json(path, default):
    if os.path.exists(path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            return default
    return default

def save_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

users_db = load_json(USERS_FILE, {})
pays_db = load_json(PAYS_FILE, {})

def get_user(uid):
    s = str(uid)
    if s not in users_db:
        rc = "".join(random.choices(string.ascii_uppercase + string.digits, k=8))
        users_db[s] = {
            "coins": 0, "ref_code": rc, "ref_by": None,
            "ref_count": 0, "chan_follow": False,
            "levels": [], "joined": datetime.now().isoformat(),
            "name": None, "uname": None
        }
        save_json(USERS_FILE, users_db)
    return users_db[s]

def add_coins(uid, amt):
    get_user(uid)["coins"] += amt
    save_json(USERS_FILE, users_db)

def use_coins(uid, amt):
    u = get_user(uid)
    if u["coins"] >= amt:
        u["coins"] -= amt
        save_json(USERS_FILE, users_db)
        return True
    return False

def has_lvl(uid, lvl):
    u = get_user(uid)
    return "all_levels" in u["levels"] or lvl in u["levels"]

def unlock(uid, lvl):
    u = get_user(uid)
    if lvl not in u["levels"]:
        u["levels"].append(lvl)
    if lvl == "all_levels":
        for x in ["a1","a2","b1","b2","c1"]:
            if x not in u["levels"]: u["levels"].append(x)
    save_json(USERS_FILE, users_db)

# ═══════════════════════════════════════════════════════
# 📚 المحتوى
# ═══════════════════════════════════════════════════════

PLANS = {
    "a1": """📗 *خطة A1→A2 (3-4 أشهر | 45د/يوم)*

📺 فيديوهات:
• BBC Starting Out: https://www.bbc.co.uk/learningenglish/english/features/starting-out
• A1 Lessons: https://www.youtube.com/playlist?list=PLXmMHVdWuJnYV5Qadz4Hb_DQstPFYj2qs
• Cambridge A1: https://www.esleschool.com/pre-a1-starters/

📖 قصص:
• Fire on the Mountain: https://freegradedreaders.com/wordpress/a1/
• English e-Reader: https://english-e-reader.net/

🎯 قواعد:
• Present Simple: https://test-english.com/grammar-points/a1/present-simple/
• Past Simple: https://test-english.com/grammar-points/a1/past-simple/
• Can/Can't: https://test-english.com/grammar-points/a1/can-cant/

🗣️ قوالب:
"Hello, my name is ___. I am from ___."
"I wake up at ___. I have breakfast at ___."
"I would like a ___, please."

📋 كلمات: be, have, do, go, come, eat, drink, sleep, work, family, house, food, water, time, day, week, friend, big, small, happy, sad, tired, hungry

🎧 استماع:
• BBC 6 Minute English: https://www.bbc.co.uk/learningenglish/english/features/6-minute-english
• British Council A1: https://learnenglish.britishcouncil.org/skills/listening/a1""",

    "a2": """📘 *خطة A2→B1 (4-5 أشهر | 60د/يوم)*

📺 فيديوهات:
• Elementary A2: https://www.youtube.com/playlist?list=PLv4XgHS4V3TKcZ9BOyapPYBJdSWOWOX9s
• BBC 6 Minute English: https://www.bbc.co.uk/learningenglish/english/features/6-minute-english

📖 قصص:
• English e-Reader A2: https://english-e-reader.net/
• Oxford Bookworms: https://elt.oup.com/catalogue/items/global/graded_readers/oxford_bookworms_library/

🎯 قواعد:
• Present Perfect: https://test-english.com/grammar-points/a2/present-perfect/
• Will vs Going to: https://test-english.com/grammar-points/a2/will-vs-going-to/
• First Conditional: https://test-english.com/grammar-points/a2/first-conditional/

🗣️ قوالب:
"Last week, I went to ___. It was ___."
"Next weekend, I'm going to ___."
"You should ___." / "In my opinion, ___."

📋 كلمات: decide, explain, improve, invite, offer, prefer, promise, remember, suggest, experience, opportunity, problem, solution, amazing, awful, comfortable

🎧 استماع:
• BBC Elementary: https://www.bbc.co.uk/learningenglish/english/features/elementary-podcasts
• ESL Lab Medium: https://www.esl-lab.com/medium/""",

    "b1": """📙 *خطة B1→B2 (5-6 أشهر | 75د/يوم)*

📺 فيديوهات:
• BBC 6 Minute English: https://www.bbc.co.uk/learningenglish/english/features/6-minute-english
• BBC The English We Speak: https://www.bbc.co.uk/learningenglish/english/features/the-english-we-speak
• Luke's Podcast: https://teacherluke.co.uk/

📖 قراءة:
• News in Levels: https://www.newsinlevels.com/
• CommonLit: https://www.commonlit.org/
• English e-Reader B1: https://english-e-reader.net/

🎯 قواعد:
• Second Conditional: https://test-english.com/grammar-points/b1/second-conditional/
• Passive Voice: https://test-english.com/grammar-points/b1/passive-voice/
• Reported Speech: https://test-english.com/grammar-points/b1/reported-speech/
• Phrasal Verbs: https://test-english.com/grammar-points/b1/phrasal-verbs/

🗣️ قوالب:
"I see your point, but ___."
"On the one hand ___, on the other hand ___."
"The main problem is ___. One solution would be ___."

📋 كلمات: make a decision, take responsibility, give up, turn out, carry on, furthermore, nevertheless, analyze, evaluate, significant

🎧 استماع:
• Elllo.org: https://www.elllo.org/english/index.htm
• British Council B1: https://learnenglish.britishcouncil.org/free-resources/listening/b1""",

    "b2": """📕 *خطة B2→C1 (6-8 أشهر | 90د/يوم)*

📺 فيديوهات:
• BBC Advanced: https://www.bbc.co.uk/learningenglish/english/features/advanced
• TED Talks: https://www.ted.com/talks
• The Daily (NYT): https://www.nytimes.com/column/the-daily

📖 قراءة:
• The Economist: https://www.economist.com/
• National Geographic: https://www.nationalgeographic.com/
• British Council B2: https://learnenglish.britishcouncil.org/free-resources/reading/b2

🎯 قواعد:
• Third Conditional: https://test-english.com/grammar-points/b2/third-conditional/
• Inversion: https://test-english.com/grammar-points/b2/inversion/
• Mixed Conditionals: https://test-english.com/grammar-points/b2/mixed-conditionals/
• Participle Clauses: https://test-english.com/grammar-points/b2/participle-clauses/

🗣️ قوالب:
"While it is true that ___, it would be misleading to suggest that ___."
"The evidence suggests that ___. However, a minority argue that ___."

📋 كلمات: acknowledge, challenge, contradict, imply, justify, ambiguous, coherent, controversial, detrimental, inevitable, profound

🎧 استماع:
• BBC World Service: https://www.bbc.co.uk/sounds
• Luke's Podcast: https://teacherluke.co.uk/""",

    "c1": """📓 *خطة C1→C2 (8-12 شهر | 90-120د/يوم)*

📺 فيديوهات:
• BBC Advanced C1-C2: https://www.bbc.co.uk/learningenglish/english/features/advanced
• Cambridge C2 Prep: https://www.cambridgeenglish.org/exams-and-tests/qualifications/proficiency/preparation/
• English with Lucy C2: https://www.youtube.com/@EnglishwithLucy

📖 قراءة:
• The New Yorker: https://www.newyorker.com/
• Academic Journals: https://www.jstor.org/
• British Council C2: https://learnenglish.britishcouncil.org/level/understand-your-level/c2-proficiency

🎯 قواعد:
• Subjunctive: https://test-english.com/grammar-points/c1/subjunctive/
• Ellipsis: https://test-english.com/grammar-points/c2/ellipsis-substitution/
• Complex Inversion: https://test-english.com/grammar-points/c2/inversion-advanced/

🗣️ قوالب:
"Notwithstanding the aforementioned arguments, it is imperative to recognize that ___."
"In light of the evidence, it is reasonable to conclude that ___."

📋 كلمات: allude, ascertain, corroborate, exacerbate, mitigate, postulate, contentious, disparate, equivocal, fallacious, pervasive, tenacious

🎧 استماع:
• BBC Reel: https://www.bbc.com/reel
• The Moth Podcast: https://themoth.org/""",
}

FREE_RES = """🛠️ *المصادر المجانية*

✍️ كتابة:
• Write & Improve: https://writeandimprove.com/
• Grammarly: https://www.grammarly.com/

📚 قاموس:
• Cambridge: https://dictionary.cambridge.org/
• Merriam-Webster: https://www.merriam-webster.com/

🧠 حفظ:
• Anki: https://apps.ankiweb.net/
• Quizlet: https://quizlet.com/

📝 قواعد:
• Test-English: https://test-english.com/
• Perfect Grammar: https://www.perfect-english-grammar.com/

🎓 IELTS:
• British Council: https://www.britishcouncil.org/exam/ielts
• IELTS Liz: https://ieltsliz.com/
• Magoosh: https://magoosh.com/ielts/

📖 قصص:
• English e-Reader: https://english-e-reader.net/
• Free Graded Readers: https://freegradedreaders.com/wordpress/

⚠️ خالٍ من الموسيقى - حلال 100%"""

TIPS = """💡 *نصائح ذهبية*

1️⃣ الاتساق: 30-45 دقيقة يومياً أفضل من 3 ساعات مرة واحدة
2️⃣ Shadowing: كرر ما تسمعه بصوتك
3️⃣ الكولوكيشن: احفظ الكلمات في جمل
4️⃣ القياس: اختبر مستواك كل شهر
5️⃣ الاهتمام: اختر مواضيع تحبها
6️⃣ الإخراج = التعلم: اكتب وتحدث
7️⃣ لا تتوقف عند كل كلمة: تخمين من السياق
8️⃣ 20 دقيقة قراءة يومياً"""

# ═══════════════════════════════════════════════════════
# ⌨️ الأزرار
# ═══════════════════════════════════════════════════════

def main_kb():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("📚 خطط التعلم", callback_data="menu_plans")],
        [InlineKeyboardButton("💰 محفظتي", callback_data="menu_wallet"),
         InlineKeyboardButton("🎁 إحالة", callback_data="menu_ref")],
        [InlineKeyboardButton("🛒 المتجر", callback_data="menu_shop")],
        [InlineKeyboardButton("🛠️ مصادر مجانية", callback_data="menu_free")],
        [InlineKeyboardButton("💡 نصائح", callback_data="menu_tips")],
        [InlineKeyboardButton("📢 متابعة القناة", callback_data="menu_chan")],
    ])

def plans_kb():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("📗 A1→A2", callback_data="plan_a1"),
         InlineKeyboardButton("📘 A2→B1", callback_data="plan_a2")],
        [InlineKeyboardButton("📙 B1→B2", callback_data="plan_b1"),
         InlineKeyboardButton("📕 B2→C1", callback_data="plan_b2")],
        [InlineKeyboardButton("📓 C1→C2", callback_data="plan_c1")],
        [InlineKeyboardButton("🔙 رجوع", callback_data="back_main")],
    ])

def shop_kb():
    btns = []
    for k, p in PACKAGES.items():
        btns.append([InlineKeyboardButton(f"{p['name']} — {p['price']}دج", callback_data=f"buy_{k}")])
    btns.append([InlineKeyboardButton("🔙 رجوع", callback_data="back_main")])
    return InlineKeyboardMarkup(btns)

def back_kb(cd="back_main"):
    return InlineKeyboardMarkup([[InlineKeyboardButton("🔙 رجوع", callback_data=cd)]])


# ═══════════════════════════════════════════════════════
# 🤖 المعالجات
# ═══════════════════════════════════════════════════════

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    uid = user.id
    ud = get_user(uid)
    ud["name"] = user.first_name
    ud["uname"] = user.username
    save_json(USERS_FILE, users_db)

    args = context.args
    if args and not ud["ref_by"]:
        rc = args[0].strip().upper()
        for k, v in users_db.items():
            if v["ref_code"] == rc and int(k) != uid:
                ud["ref_by"] = rc
                add_coins(uid, REF_NEW)
                add_coins(int(k), REF_OLD)
                users_db[k]["ref_count"] = users_db[k].get("ref_count", 0) + 1
                save_json(USERS_FILE, users_db)
                try:
                    await context.bot.send_message(int(k), f"🎉 شخص جديد عبر رابطك! ربحت {REF_OLD} كوينز!")
                except:
                    pass
                break
        save_json(USERS_FILE, users_db)

    ref = f"https://t.me/{context.bot.username}?start={ud['ref_code']}"
    text = f"""👋 أهلاً *{user.first_name}*!

🤖 بوت ABDELHAK ENGLISH
📚 تعلم الإنجليزية A1→C2
💰 رصيدك: *{ud['coins']}* كوينز
🔗 كودك: `{ud['ref_code']}`

*اختر من القائمة:*"""
    await update.message.reply_text(text, reply_markup=main_kb(), parse_mode="Markdown")

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("""📋 الأوامر:
/start — الرئيسية
/help — المساعدة
/wallet — محفظتك
/shop — المتجر
/referral — إحالتك
/channel — متابعة القناة
/admin — لوحة الأدمن (لك فقط)""", reply_markup=main_kb())

async def wallet_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = update.effective_user.id
    ud = get_user(uid)
    ref = f"https://t.me/{context.bot.username}?start={ud['ref_code']}"
    text = f"""💰 *محفظتك*

رصيد: *{ud['coins']}* كوينز
إحالات: *{ud['ref_count']}*
مستويات مفتوحة: *{len(ud['levels'])}*

🔗 رابطك:
`{ref}`"""
    await update.message.reply_text(text, reply_markup=main_kb(), parse_mode="Markdown", disable_web_page_preview=True)

async def ref_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = update.effective_user.id
    ud = get_user(uid)
    ref = f"https://t.me/{context.bot.username}?start={ud['ref_code']}"
    text = f"""🎁 *نظام الإحالة*

🔗 رابطك:
`{ref}`

🎉 كل صديق ينضم:
• أنت: +{REF_OLD} كوينز
• هو: +{REF_NEW} كوينز"""
    kb = InlineKeyboardMarkup([
        [InlineKeyboardButton("📤 مشاركة", url=f"https://t.me/share/url?url={ref}&text=بوت%20تعلم%20الإنجليزية%20A1-C2!")],
        [InlineKeyboardButton("🔙 رجوع", callback_data="back_main")]
    ])
    await update.message.reply_text(text, reply_markup=kb, parse_mode="Markdown", disable_web_page_preview=True)

async def shop_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = f"""🛒 *المتجر*

الدفع عبر CCP/BPost:
`{CCP_NUMBER}`

اختر باقتك:"""
    await update.message.reply_text(text, reply_markup=shop_kb(), parse_mode="Markdown")

async def chan_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = update.effective_user.id
    ud = get_user(uid)
    try:
        m = await context.bot.get_chat_member(CHANNEL_USERNAME, uid)
        if m.status in ["member", "administrator", "creator"]:
            if not ud["chan_follow"]:
                add_coins(uid, CHAN_COIN)
                ud["chan_follow"] = True
                save_json(USERS_FILE, users_db)
                await update.message.reply_text(f"✅ تتابع القناة! 🎉 ربحت {CHAN_COIN} كوينز!", reply_markup=main_kb())
            else:
                await update.message.reply_text("✅ استلمت مكافأتك مسبقاً.", reply_markup=main_kb())
        else:
            kb = InlineKeyboardMarkup([
                [InlineKeyboardButton("📢 اشترك", url=f"https://t.me/{CHANNEL_USERNAME.lstrip('@')}")],
                [InlineKeyboardButton("✅ تحقق", callback_data="menu_chan")],
                [InlineKeyboardButton("🔙 رجوع", callback_data="back_main")]
            ])
            await update.message.reply_text(f"📢 اشترك في {CHANNEL_USERNAME} أولاً:", reply_markup=kb)
    except:
        await update.message.reply_text("⚠️ تأكد من أن البوت أدمن في القناة.", reply_markup=main_kb())

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    d = q.data
    uid = update.effective_user.id
    ud = get_user(uid)
    bot_uname = context.bot.username

    if d == "back_main":
        ref = f"https://t.me/{bot_uname}?start={ud['ref_code']}"
        await q.edit_message_text(
            f"👋 مرحباً مجدداً!\n\n💰 رصيدك: *{ud['coins']}* كوينز\n🔗 كودك: `{ud['ref_code']}`\n\n*اختر:*",
            reply_markup=main_kb(), parse_mode="Markdown")

    elif d == "menu_plans":
        await q.edit_message_text("📚 *اختر مستواك:*\n\n⚠️ بعضها يتطلب شراء", reply_markup=plans_kb(), parse_mode="Markdown")

    elif d == "menu_wallet":
        ref = f"https://t.me/{bot_uname}?start={ud['ref_code']}"
        await q.edit_message_text(
            f"💰 *محفظتك*\n\nرصيد: *{ud['coins']}* كوينز\nإحالات: *{ud['ref_count']}*\nمستويات: *{len(ud['levels'])}*\n\n🔗 `{ref}`",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("🛒 المتجر", callback_data="menu_shop")],
                [InlineKeyboardButton("🔙 رجوع", callback_data="back_main")]
            ]), parse_mode="Markdown", disable_web_page_preview=True)

    elif d == "menu_ref":
        ref = f"https://t.me/{bot_uname}?start={ud['ref_code']}"
        await q.edit_message_text(
            f"🎁 *إحالة*\n\n🔗 `{ref}`\n\n🎉 أنت +{REF_OLD} | صديقك +{REF_NEW}",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("📤 مشاركة", url=f"https://t.me/share/url?url={ref}&text=بوت%20تعلم%20الإنجليزية%20A1-C2!")],
                [InlineKeyboardButton("🔙 رجوع", callback_data="back_main")]
            ]), parse_mode="Markdown", disable_web_page_preview=True)

    elif d == "menu_shop":
        await q.edit_message_text(f"🛒 *المتجر*\n\n📱 `{CCP_NUMBER}`\n\nاختر:", reply_markup=shop_kb(), parse_mode="Markdown")

    elif d == "menu_free":
        await q.edit_message_text(FREE_RES, reply_markup=back_kb(), parse_mode="Markdown", disable_web_page_preview=True)

    elif d == "menu_tips":
        await q.edit_message_text(TIPS, reply_markup=back_kb(), parse_mode="Markdown")

    elif d == "menu_chan":
        try:
            m = await context.bot.get_chat_member(CHANNEL_USERNAME, uid)
            if m.status in ["member", "administrator", "creator"]:
                if not ud["chan_follow"]:
                    add_coins(uid, CHAN_COIN)
                    ud["chan_follow"] = True
                    save_json(USERS_FILE, users_db)
                    await q.edit_message_text(f"✅ تتابع القناة! 🎉 ربحت {CHAN_COIN} كوينز!", reply_markup=back_kb())
                else:
                    await q.edit_message_text("✅ استلمت المكافأة مسبقاً.", reply_markup=back_kb())
            else:
                await q.edit_message_text(
                    f"📢 اشترك أولاً:\n{CHANNEL_USERNAME}",
                    reply_markup=InlineKeyboardMarkup([
                        [InlineKeyboardButton("📢 اشترك", url=f"https://t.me/{CHANNEL_USERNAME.lstrip('@')}")],
                        [InlineKeyboardButton("✅ تحقق", callback_data="menu_chan")],
                        [InlineKeyboardButton("🔙 رجوع", callback_data="back_main")]
                    ]))
        except:
            await q.edit_message_text("⚠️ خطأ. تأكد أن البوت أدمن في القناة.", reply_markup=back_kb())

    elif d.startswith("plan_"):
        lvl = d.replace("plan_", "")
        if has_lvl(uid, lvl):
            plan_text = PLANS.get(lvl, "غير موجود")
            if len(plan_text) > 4000:
                parts = [plan_text[i:i+4000] for i in range(0, len(plan_text), 4000)]
                for i, part in enumerate(parts):
                    if i == 0:
                        await q.edit_message_text(part, parse_mode="Markdown", disable_web_page_preview=True)
                    else:
                        await context.bot.send_message(uid, part, parse_mode="Markdown", disable_web_page_preview=True)
                await context.bot.send_message(uid, "🔙 رجوع", reply_markup=back_kb("menu_plans"))
            else:
                await q.edit_message_text(plan_text, reply_markup=back_kb("menu_plans"), parse_mode="Markdown", disable_web_page_preview=True)
        else:
            pk = f"level_{lvl}"
            if pk in PACKAGES:
                p = PACKAGES[pk]
                await q.edit_message_text(
                    f"🔒 *مقفل*\n\n{p['name']}\n💰 {p['coins']} كوينز (أو {p['price']} دج)\nرصيدك: {ud['coins']}",
                    reply_markup=InlineKeyboardMarkup([
                        [InlineKeyboardButton(f"🔓 بـ {p['coins']} كوينز", callback_data=f"unlock_coin_{lvl}")],
                        [InlineKeyboardButton(f"💳 دفع {p['price']} دج", callback_data=f"unlock_pay_{lvl}")],
                        [InlineKeyboardButton("🔙 رجوع", callback_data="menu_plans")]
                    ]), parse_mode="Markdown")
            else:
                await q.edit_message_text("⚠️ خطأ", reply_markup=back_kb("menu_plans"))

    elif d.startswith("unlock_coin_"):
        lvl = d.replace("unlock_coin_", "")
        pk = f"level_{lvl}"
        p = PACKAGES[pk]
        if use_coins(uid, p["coins"]):
            unlock(uid, lvl)
            await q.edit_message_text(
                f"🎉 تم فتح {p['name']}!\n💰 المتبقي: {ud['coins']} كوينز",
                reply_markup=InlineKeyboardMarkup([
                    [InlineKeyboardButton("📖 عرض الخطة", callback_data=f"plan_{lvl}")],
                    [InlineKeyboardButton("🔙 رجوع", callback_data="menu_plans")]
                ]), parse_mode="Markdown")
        else:
            await q.edit_message_text(
                f"❌ رصيد غير كافٍ!\nتحتاج: {p['coins']} | رصيدك: {ud['coins']}",
                reply_markup=InlineKeyboardMarkup([
                    [InlineKeyboardButton("🛒 المتجر", callback_data="menu_shop")],
                    [InlineKeyboardButton("🎁 إحالة", callback_data="menu_ref")],
                    [InlineKeyboardButton("🔙 رجوع", callback_data="menu_plans")]
                ]), parse_mode="Markdown")

    elif d.startswith("unlock_pay_"):
        lvl = d.replace("unlock_pay_", "")
        pk = f"level_{lvl}"
        p = PACKAGES[pk]
        await q.edit_message_text(
            f"💳 *شراء {p['name']}*\n\nالسعر: *{p['price']} دج*\n\n📱 ارسل المال إلى:\n`{CCP_NUMBER}`\n\n✅ ثم ارسل إيصال الدفع هنا.",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("📤 إرسال إيصال", callback_data=f"paystart_{lvl}")],
                [InlineKeyboardButton("🔙 رجوع", callback_data=f"plan_{lvl}")]
            ]), parse_mode="Markdown")

    elif d.startswith("buy_"):
        pkg_key = d.replace("buy_", "")
        if pkg_key in PACKAGES:
            p = PACKAGES[pkg_key]
            if "coins_" in pkg_key:
                await q.edit_message_text(
                    f"💰 *شراء {p['name']}*\n\nالسعر: *{p['price']} دج*\nستحصل على: *{p['coins']}* كوينز\n\n📱 ارسل المال إلى:\n`{CCP_NUMBER}`\n\n✅ ثم ارسل إيصال الدفع.",
                    reply_markup=InlineKeyboardMarkup([
                        [InlineKeyboardButton("📤 إرسال إيصال", callback_data=f"paystart_{pkg_key}")],
                        [InlineKeyboardButton("🔙 رجوع", callback_data="menu_shop")]
                    ]), parse_mode="Markdown")
            else:
                await q.edit_message_text(
                    f"🔒 *{p['name']}*\n\nالسعر: *{p['price']} دج*\n\n📱 `{CCP_NUMBER}`\n\nاختر طريقة الشراء:",
                    reply_markup=InlineKeyboardMarkup([
                        [InlineKeyboardButton(f"🔓 بـ {p['coins']} كوينز", callback_data=f"unlock_coin_{pkg_key.replace('level_','')}")],
                        [InlineKeyboardButton(f"💳 دفع {p['price']} دج", callback_data=f"unlock_pay_{pkg_key.replace('level_','')}")],
                        [InlineKeyboardButton("🔙 رجوع", callback_data="menu_shop")]
                    ]), parse_mode="Markdown")
        else:
            await q.edit_message_text("⚠️ خطأ", reply_markup=back_kb("menu_shop"))


# ═══════════════════════════════════════════════════════
# 💳 نظام الدفع
# ═══════════════════════════════════════════════════════

PAY_CCP, PAY_PIC = range(2)
pay_context = {}

async def pay_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    pkg = q.data.replace("paystart_", "")
    pay_context[update.effective_user.id] = {"pkg": pkg}
    await q.edit_message_text(
        "📱 أرسل *رقم عملية الدفع* (CCP أو بريدي موب):",
        reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("❌ إلغاء", callback_data="cancel_pay")]]),
        parse_mode="Markdown")
    return PAY_CCP

async def pay_ccp(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = update.effective_user.id
    pay_context[uid]["ccp"] = update.message.text
    await update.message.reply_text(
        "📸 الآن أرسل *صورة إيصال الدفع*:",
        reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("❌ إلغاء", callback_data="cancel_pay")]]),
        parse_mode="Markdown")
    return PAY_PIC

async def pay_pic(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = update.effective_user.id
    user = update.effective_user
    ccp = pay_context[uid].get("ccp", "غير معروف")
    pkg = pay_context[uid].get("pkg", "غير معروف")

    pid = f"PAY_{datetime.now().strftime('%Y%m%d%H%M%S')}_{uid}"
    pays_db[pid] = {
        "user_id": uid,
        "ccp": ccp,
        "pkg": pkg,
        "status": "pending",
        "date": datetime.now().isoformat(),
        "msg_id": update.message.message_id,
    }
    save_json(PAYS_FILE, pays_db)

    pkg_name = PACKAGES.get(pkg, {}).get("name", pkg)
    admin_text = f"""🆕 *طلب دفع جديد*

👤 المستخدم: [{user.first_name}](tg://user?id={uid})
🆔 ID: `{uid}`
📦 الباقة: {pkg_name}
📱 رقم العملية: `{ccp}`
🆔 رقم الطلب: `{pid}`

💰 رصيده: {get_user(uid)['coins']} كوينز"""

    kb = InlineKeyboardMarkup([
        [InlineKeyboardButton("✅ قبول", callback_data=f"adm_appr_{pid}"),
         InlineKeyboardButton("❌ رفض", callback_data=f"adm_rej_{pid}")],
        [InlineKeyboardButton("📨 مراسلة", url=f"tg://user?id={uid}")]
    ])

    try:
        await context.bot.send_message(ADMIN_ID, admin_text, reply_markup=kb, parse_mode="Markdown")
        await context.bot.forward_message(ADMIN_ID, uid, update.message.message_id)
    except Exception as e:
        logger.error(f"Failed to notify admin: {e}")

    await update.message.reply_text(
        "✅ تم إرسال طلبك!\nسيتم المراجعة خلال 24 ساعة.",
        reply_markup=main_kb())
    pay_context.pop(uid, None)
    return ConversationHandler.END

async def pay_cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    pay_context.pop(update.effective_user.id, None)
    await q.edit_message_text("❌ تم الإلغاء.", reply_markup=main_kb())
    return ConversationHandler.END

# ═══════════════════════════════════════════════════════
# 🔧 لوحة الأدمن
# ═══════════════════════════════════════════════════════

async def admin_panel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID:
        await update.message.reply_text("⛔ ممنوع!")
        return
    total = len(users_db)
    pending = len([p for p in pays_db.values() if p["status"] == "pending"])
    await update.message.reply_text(
        f"🔧 *لوحة الأدمن*\n\n👥 مستخدمين: {total}\n⏳ دفعات معلقة: {pending}\n\n*الأوامر:*\n/admin — هذه اللوحة\n/stats — إحصائيات\n/broadcast — رسالة جماعية\n/pending — الدفعات المعلقة",
        parse_mode="Markdown")

async def stats_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID:
        return
    total = len(users_db)
    coins = sum(u.get("coins", 0) for u in users_db.values())
    refs = sum(u.get("ref_count", 0) for u in users_db.values())
    pending = len([p for p in pays_db.values() if p["status"] == "pending"])
    approved = len([p for p in pays_db.values() if p["status"] == "approved"])
    await update.message.reply_text(
        f"📊 *إحصائيات*\n\n👥 مستخدمين: {total}\n💰 إجمالي كوينز: {coins}\n🎁 إجمالي إحالات: {refs}\n⏳ معلقة: {pending}\n✅ مقبولة: {approved}",
        parse_mode="Markdown")

async def pending_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID:
        return
    pending = [(k, v) for k, v in pays_db.items() if v["status"] == "pending"]
    if not pending:
        await update.message.reply_text("✅ لا توجد دفعات معلقة.")
        return
    text = "⏳ *الدفعات المعلقة:*\n\n"
    for pid, p in pending[:10]:
        ud = get_user(p["user_id"])
        name = ud.get("name", "غير معروف")
        pkg = PACKAGES.get(p.get("pkg", ""), {}).get("name", p.get("pkg", ""))
        text += f"🆔 `{pid}`\n👤 {name}\n📦 {pkg}\n📱 `{p['ccp']}`\n\n"
    await update.message.reply_text(text, parse_mode="Markdown")

async def broadcast_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID:
        return
    if not context.args:
        await update.message.reply_text("⚠️ الاستخدام: /broadcast رسالتك هنا")
        return
    msg = " ".join(context.args)
    count = 0
    for uid in users_db:
        try:
            await context.bot.send_message(int(uid), f"📢 *إشعار من الأدمن:*\n\n{msg}", parse_mode="Markdown")
            count += 1
        except:
            pass
    await update.message.reply_text(f"✅ تم الإرسال لـ {count} مستخدم.")

async def admin_approve(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    if update.effective_user.id != ADMIN_ID:
        await q.answer("⛔", show_alert=True)
        return
    pid = q.data.replace("adm_appr_", "")
    p = pays_db.get(pid)
    if not p:
        await q.edit_message_text("⚠️ غير موجود")
        return
    p["status"] = "approved"
    save_json(PAYS_FILE, pays_db)
    uid = p["user_id"]
    pkg = p.get("pkg", "")

    if pkg.startswith("coins_"):
        coins = PACKAGES[pkg]["coins"]
        add_coins(uid, coins)
        await context.bot.send_message(uid, f"🎉 تم تأكيد دفعك!\n💰 تم إضافة {coins} كوينز.", reply_markup=main_kb())
    elif pkg.startswith("level_"):
        lvl = pkg.replace("level_", "")
        unlock(uid, lvl)
        await context.bot.send_message(uid, f"🎉 تم تأكيد دفعك!\n🔓 تم فتح {PACKAGES[pkg]['name']}.", reply_markup=main_kb())
    elif pkg == "all_levels":
        unlock(uid, "all_levels")
        await context.bot.send_message(uid, "🎉 تم تأكيد دفعك!\n🔓 تم فتح جميع المستويات!", reply_markup=main_kb())

    await q.edit_message_text(f"✅ تم قبول {pid}")

async def admin_reject(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    if update.effective_user.id != ADMIN_ID:
        await q.answer("⛔", show_alert=True)
        return
    pid = q.data.replace("adm_rej_", "")
    p = pays_db.get(pid)
    if p:
        p["status"] = "rejected"
        save_json(PAYS_FILE, pays_db)
        await context.bot.send_message(p["user_id"], "❌ تم رفض طلب الدفع. تواصل مع الدعم.")
        await q.edit_message_text(f"❌ تم رفض {pid}")

# ═══════════════════════════════════════════════════════
# 🚀 التشغيل
# ═══════════════════════════════════════════════════════

def main():
    app = Application.builder().token(TOKEN).build()

    pay_conv = ConversationHandler(
        entry_points=[CallbackQueryHandler(pay_start, pattern="^paystart_")],
        states={
            PAY_CCP: [MessageHandler(filters.TEXT & ~filters.COMMAND, pay_ccp)],
            PAY_PIC: [MessageHandler(filters.PHOTO, pay_pic)],
        },
        fallbacks=[CallbackQueryHandler(pay_cancel, pattern="^cancel_pay$")],
    )

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_handler(CommandHandler("wallet", wallet_cmd))
    app.add_handler(CommandHandler("shop", shop_cmd))
    app.add_handler(CommandHandler("referral", ref_cmd))
    app.add_handler(CommandHandler("channel", chan_cmd))
    app.add_handler(CommandHandler("admin", admin_panel))
    app.add_handler(CommandHandler("stats", stats_cmd))
    app.add_handler(CommandHandler("pending", pending_cmd))
    app.add_handler(CommandHandler("broadcast", broadcast_cmd))
    app.add_handler(pay_conv)
    app.add_handler(CallbackQueryHandler(admin_approve, pattern="^adm_appr_"))
    app.add_handler(CallbackQueryHandler(admin_reject, pattern="^adm_rej_"))
    app.add_handler(CallbackQueryHandler(button_handler))

    print("🤖 بوت ABDELHAK ENGLISH يعمل الآن!")
    print("اضغط Ctrl+C للإيقاف.")
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
