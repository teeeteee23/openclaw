"""
Telegram Bot Integration for OpenClaw.
Responds to direct messages and group mentions.
"""

import os
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)


class TelegramBot:
    def __init__(self, runtime):
        self.runtime = runtime
        self.token = os.getenv("TELEGRAM_TOKEN")
        self.app = ApplicationBuilder().token(self.token).build()
        self._register_handlers()

    def _register_handlers(self):
        runtime = self.runtime

        async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
            await update.message.reply_text(
                "👋 Hi! I'm your OpenClaw AI assistant.\n"
                "Send me a message and I'll respond.\n\n"
                "Commands:\n"
                "/clear — Clear your conversation history\n"
                "/status — Show system status"
            )

        async def clear(update: Update, context: ContextTypes.DEFAULT_TYPE):
            user_id = str(update.effective_user.id)
            runtime.memory.clear_user(user_id)
            await update.message.reply_text("✅ Memory cleared. Fresh start!")

        async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
            stats = runtime.memory.stats()
            provider = type(runtime.provider).__name__
            await update.message.reply_text(
                f"🤖 OpenClaw Status\n"
                f"Provider: {provider}\n"
                f"Total users: {stats['total_users']}\n"
                f"Total messages: {stats['total_messages']}"
            )

        async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
            if not update.message or not update.message.text:
                return

            user_id = str(update.effective_user.id)
            username = update.effective_user.first_name or "User"
            text = update.message.text

            # In groups, only respond to mentions
            if update.message.chat.type != "private":
                bot_username = context.bot.username
                if f"@{bot_username}" not in text:
                    return
                text = text.replace(f"@{bot_username}", "").strip()

            await context.bot.send_chat_action(
                chat_id=update.effective_chat.id,
                action="typing"
            )

            response = await runtime.respond(
                user_id=user_id,
                message=text,
                platform="telegram",
                username=username,
            )

            # Telegram limit is 4096 chars
            if len(response) <= 4096:
                await update.message.reply_text(response)
            else:
                chunks = [response[i:i+4000] for i in range(0, len(response), 4000)]
                for chunk in chunks:
                    await update.message.reply_text(chunk)

        self.app.add_handler(CommandHandler("start", start))
        self.app.add_handler(CommandHandler("clear", clear))
        self.app.add_handler(CommandHandler("status", status))
        self.app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    async def start(self):
        print(f"[Telegram] Bot starting...")
        await self.app.initialize()
        await self.app.start()
        await self.app.updater.start_polling()
        print(f"[Telegram] Bot running.")
        await self.app.updater.idle()
