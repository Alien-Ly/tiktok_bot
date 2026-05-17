import telebot
import requests

TOKEN = "8592126982:AAGh-5QWqWAqBW7n8CrPUdzHxiZsRKvYox0"

bot = telebot.TeleBot(TOKEN)

print("Bot running...")

@bot.message_handler(commands=['start'])
def start(message):

    bot.reply_to(
        message,
        "✅ Send TikTok link   :\n\n"
        "🤖 Bot auto downloads   :\n\n"
        "- Video   ▶️\n\n"
        "- MP3   🎵\n\n"
        "- Images   🏞️"
    )

@bot.message_handler(func=lambda message: True)
def download_tiktok(message):

    chat_id = message.chat.id
    url = message.text.strip()

    if "tiktok.com" not in url:

        bot.send_message(chat_id, "Send valid TikTok link")
        return

    try:

        bot.send_message(chat_id, "⬇️ Downloading...")

        api = f"https://tikwm.com/api/?url={url}"

        response = requests.get(api, timeout=20)
        json_data = response.json()

        if json_data.get("code") != 0:

            bot.send_message(chat_id, "Failed to get TikTok data")
            return

        data = json_data["data"]

        # =========================
        # VIDEO
        # =========================
        video = data.get("play")

        if video:

            try:

                bot.send_video(
                    chat_id,
                    video,
                    caption="TikTok Video ▶️"
                )

            except Exception as e:

                print("Video Error:", e)

        # =========================
        # MP3
        # =========================
        music = data.get("music")

        if music:

            try:

                bot.send_audio(
                    chat_id,
                    music,
                    caption="TikTok MP3 🎵"
                )

            except Exception as e:

                print("MP3 Error:", e)

        # =========================
        # IMAGES
        # =========================
        images = data.get("images")

        if images:

            for image in images:

                try:

                    bot.send_photo(
                        chat_id,
                        image,
                        caption="TikTok Image 🏞️"
                    )

                except Exception as e:

                    print("Image Error:", e)

        # NOTHING FOUND
        if not video and not music and not images:

            bot.send_message(
                chat_id,
                "Nothing downloadable found"
            )

    except Exception as error:

        print(error)

        bot.send_message(
            chat_id,
            "Error downloading TikTok"
        )

bot.infinity_polling(skip_pending=True)