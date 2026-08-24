import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters

# Берём токен из переменных окружения (БЕЗОПАСНО!)
TOKEN = os.environ.get("BOT_TOKEN")

if not TOKEN:
    raise ValueError("Токен не найден! Добавьте BOT_TOKEN в переменные окружения.")

# Команда /start
async def start(update: Update, context):
    await update.message.reply_text(
        "👋 Привет! Я бот-помощник.\n"
        "Отправь мне любое сообщение, и я его повторю!"
    )

# Команда /help
async def help_command(update: Update, context):
    await update.message.reply_text(
        "📖 Доступные команды:\n"
        "/start - приветствие\n"
        "/help - эта справка\n\n"
        "Просто напиши что-нибудь!"
    )

# Ответ на текстовые сообщения
async def echo(update: Update, context):
    text = update.message.text
    user = update.message.from_user.first_name
    await update.message.reply_text(f"🔊 {user}, вы написали: {text}")

# Запуск бота
def main():
    print("🚀 Бот запускается...")
    app = Application.builder().token(TOKEN).build()

    # Регистрируем команды
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    
    # Регистрируем обработчик текстовых сообщений
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

    print("✅ Бот успешно запущен и готов к работе!")
    app.run_polling()

if __name__ == "__main__":
    main()