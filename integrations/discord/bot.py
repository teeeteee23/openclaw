"""
Discord Bot Integration for OpenClaw.
Responds to mentions and DMs. Supports slash commands.
"""

import os
import discord
from discord.ext import commands
from discord import app_commands


class DiscordBot:
    def __init__(self, runtime):
        self.runtime = runtime
        self.token = os.getenv("DISCORD_TOKEN")

        intents = discord.Intents.default()
        intents.message_content = True
        intents.dm_messages = True

        self.bot = commands.Bot(command_prefix="!", intents=intents)
        self._register_events()
        self._register_commands()

    def _register_events(self):
        bot = self.bot
        runtime = self.runtime

        @bot.event
        async def on_ready():
            await bot.tree.sync()
            print(f"[Discord] Logged in as {bot.user} (ID: {bot.user.id})")

        @bot.event
        async def on_message(message: discord.Message):
            if message.author.bot:
                return

            is_dm = isinstance(message.channel, discord.DMChannel)
            is_mention = bot.user in message.mentions

            if not (is_dm or is_mention):
                return

            content = message.content.replace(f"<@{bot.user.id}>", "").strip()
            if not content:
                return

            async with message.channel.typing():
                response = await runtime.respond(
                    user_id=str(message.author.id),
                    message=content,
                    platform="discord",
                    username=message.author.display_name,
                )

            # Discord has a 2000 char limit — split if needed
            if len(response) <= 2000:
                await message.reply(response)
            else:
                chunks = [response[i:i+1900] for i in range(0, len(response), 1900)]
                for chunk in chunks:
                    await message.channel.send(chunk)

            await bot.process_commands(message)

    def _register_commands(self):
        bot = self.bot
        runtime = self.runtime

        @bot.tree.command(name="ask", description="Ask OpenClaw anything")
        @app_commands.describe(question="Your question")
        async def ask(interaction: discord.Interaction, question: str):
            await interaction.response.defer()
            response = await runtime.respond(
                user_id=str(interaction.user.id),
                message=question,
                platform="discord",
                username=interaction.user.display_name,
            )
            await interaction.followup.send(response[:2000])

        @bot.tree.command(name="clear", description="Clear your conversation history")
        async def clear(interaction: discord.Interaction):
            runtime.memory.clear_user(str(interaction.user.id))
            await interaction.response.send_message("✅ Memory cleared.", ephemeral=True)

        @bot.tree.command(name="reload", description="Reload workspace files (admin only)")
        async def reload(interaction: discord.Interaction):
            admin_id = os.getenv("ADMIN_DISCORD_ID")
            if admin_id and str(interaction.user.id) != admin_id:
                await interaction.response.send_message("❌ Admin only.", ephemeral=True)
                return
            runtime.reload_workspace()
            await interaction.response.send_message("✅ Workspace reloaded.", ephemeral=True)

    async def start(self):
        await self.bot.start(self.token)
