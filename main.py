from dotenv import load_dotenv
import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

load_dotenv()

TOKEN = os.getenv("TG_TOKEN")
NAME = os.getenv("TG_BOTNAME")

#CMDs
async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
        await update.message.reply_text("Hello, I am the test bot, thanks for chatting with me!")

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
        await update.message.reply_text("What do you need help with?")

async def fun_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
        await update.message.reply_text("LOL")


#Responses

def handle_response(text: str) -> str:
        processed: str = text.lower()

        if 'hello' in processed:
                return 'Hey!'


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
        message_type: str = update.message.chat.type
        text: str = update.message.text

        print(f'User ({update.message.chat.id}) in {message_type}: "{text}"')

        #Handle group messages
        if message_type == 'group':
                if NAME in text:
                        new_text: str = text.replace(NAME, '').strip()
                        response: str = handle_response(new_text)
                else:
                        return
        else:
                response: str = handle_response(text)

        print('Bot:', response)
        await update.message.reply_text(response)

async def error(update: Update, context: ContextTypes.DEFAULT_TYPE):
        print(f'Update {update} caused error {context.error}')


if __name__ == '__main__':
        print('Starting Bot...')
        app = Application.builder().token(TOKEN).build()

        app.add_handler(CommandHandler('start', start_command))
        app.add_handler(CommandHandler('help', start_command))
        app.add_handler(CommandHandler('fun', start_command))

        app.add_handler(MessageHandler(filters.TEXT, handle_message))

        app.add_error_handler(error)

        #Polls Bot
        print("Polling...")
        app.run_polling(poll_interval=3)