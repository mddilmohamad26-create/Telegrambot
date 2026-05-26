import telebot
from telebot import types

# --- CONFIGURATION ---
API_TOKEN = '8657155690:AAEj5TXLWB-yHktO1CxlbhSFH1rzcbnLxGE' # BotFather se lo
CHANNEL_ID = '@VIP123CJ'    # Eg: @MyChannel (Bot yahan admin hona chahiye)
ADMIN_ID = 8682114076                  # Apni numeric Telegram ID dalo (Ads chalane ke liye)

bot = telebot.TeleBot(API_TOKEN)
users = set() # Temporary storage for user IDs (Ads ke liye)

# Function: Force Join Check
def is_subscribed(user_id):
    try:
        status = bot.get_chat_member(CHANNEL_ID, user_id).status
        return status in ['member', 'administrator', 'creator']
    except Exception:
        return False

@bot.message_handler(commands=['start'])
def start(message):
    user_id = message.from_user.id
    users.add(user_id) # User list mein add karna (Ads ke liye)
    
    if is_subscribed(user_id):
        # Main Menu buttons
        markup = types.InlineKeyboardMarkup(row_width=2)
        btn1 = types.InlineKeyboardButton("Support Group", url="https://t.me/YourGroup")
        btn2 = types.InlineKeyboardButton("Update Channel", url="https://t.me/YourChannel")
        markup.add(btn1, btn2)
        
        bot.send_message(message.chat.id, f"Welcome {message.from_user.first_name}! Bot active hai. ✅", reply_markup=markup)
    else:
        # Force Join Button
        markup = types.InlineKeyboardMarkup()
        join_btn = types.InlineKeyboardButton("Join Channel 📢", url=f"https://t.me/+QVTnhHONerZlZjVh('@', '')}")
        check_btn = types.InlineKeyboardButton("Joined? Click Here ✅", callback_data="check_join")
        markup.add(join_btn)
        markup.add(check_btn)
        
        bot.send_message(message.chat.id, "Bhai, pehle channel join kar tabhi bot chalega!", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data == "check_join")
def check_join_callback(call):
    if is_subscribed(call.from_user.id):
        bot.answer_callback_query(call.id, "Shabash! Ab tum bot use kar sakte ho.")
        start(call.message)
    else:
        bot.answer_callback_query(call.id, "Abhi tak join nahi kiya saale!", show_alert=True)

# Admin Command for Ads (Broadcast)
@bot.message_handler(commands=['broadcast'])
def broadcast_ads(message):
    if message.from_user.id == ADMIN_ID:
        text = message.text.split(None, 1)
        if len(text) > 1:
            ad_content = text[1]
            success = 0
            for user in users:
                try:
                    bot.send_message(user, ad_content)
                    success += 1
                except:
                    pass
            bot.reply_to(message, f"Ads sent to {success} users!")
        else:
            bot.reply_to(message, "Usage: /broadcast TERA_AD_MESSAGE")
    else:
        bot.reply_to(message, "Tu admin nahi hai, chal nikal!")

print("Bot is running...")
bot.infinity_polling()import telebot
from telebot import types

# --- CONFIGURATION ---
API_TOKEN = '8657155690:AAEj5TXLWB-yHktO1CxlbhSFH1rzcbnLxGE' # BotFather se lo
CHANNEL_ID = '@VIP123CJ'    # Eg: @MyChannel (Bot yahan admin hona chahiye)
ADMIN_ID = 8682114076                  # Apni numeric Telegram ID dalo (Ads chalane ke liye)

bot = telebot.TeleBot(API_TOKEN)
users = set() # Temporary storage for user IDs (Ads ke liye)

# Function: Force Join Check
def is_subscribed(user_id):
    try:
        status = bot.get_chat_member(CHANNEL_ID, user_id).status
        return status in ['member', 'administrator', 'creator']
    except Exception:
        return False

@bot.message_handler(commands=['start'])
def start(message):
    user_id = message.from_user.id
    users.add(user_id) # User list mein add karna (Ads ke liye)
    
    if is_subscribed(user_id):
        # Main Menu buttons
        markup = types.InlineKeyboardMarkup(row_width=2)
        btn1 = types.InlineKeyboardButton("Support Group", url="https://t.me/YourGroup")
        btn2 = types.InlineKeyboardButton("Update Channel", url="https://t.me/YourChannel")
        markup.add(btn1, btn2)
        
        bot.send_message(message.chat.id, f"Welcome {message.from_user.first_name}! Bot active hai. ✅", reply_markup=markup)
    else:
        # Force Join Button
        markup = types.InlineKeyboardMarkup()
        join_btn = types.InlineKeyboardButton("Join Channel 📢", url=f"https://t.me/+QVTnhHONerZlZjVh('@', '')}")
        check_btn = types.InlineKeyboardButton("Joined? Click Here ✅", callback_data="check_join")
        markup.add(join_btn)
        markup.add(check_btn)
        
        bot.send_message(message.chat.id, "Bhai, pehle channel join kar tabhi bot chalega!", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data == "check_join")
def check_join_callback(call):
    if is_subscribed(call.from_user.id):
        bot.answer_callback_query(call.id, "Shabash! Ab tum bot use kar sakte ho.")
        start(call.message)
    else:
        bot.answer_callback_query(call.id, "Abhi tak join nahi kiya saale!", show_alert=True)

# Admin Command for Ads (Broadcast)
@bot.message_handler(commands=['broadcast'])
def broadcast_ads(message):
    if message.from_user.id == ADMIN_ID:
        text = message.text.split(None, 1)
        if len(text) > 1:
            ad_content = text[1]
            success = 0
            for user in users:
                try:
                    bot.send_message(user, ad_content)
                    success += 1
                except:
                    pass
            bot.reply_to(message, f"Ads sent to {success} users!")
        else:
            bot.reply_to(message, "Usage: /broadcast TERA_AD_MESSAGE")
    else:
        bot.reply_to(message, "Tu admin nahi hai, chal nikal!")

print("Bot is running...")
bot.infinity_polling()