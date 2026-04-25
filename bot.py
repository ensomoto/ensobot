import os

import discord
from discord import app_commands
from discord.ext import commands


TOKEN = os.getenv("DISCORD_BOT_TOKEN")

if not TOKEN:
    raise ValueError("DISCORD_BOT_TOKEN environment variable is not set.")


intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready() -> None:
    try:
        synced = await bot.tree.sync()
        print(f"Synced {len(synced)} slash command(s).")
    except Exception as exc:
        print(f"Failed to sync slash commands: {exc}")
    print(f"Logged in as {bot.user} (ID: {bot.user.id})")


@bot.tree.command(name="hello", description="Say hello world")
async def hello_world(interaction: discord.Interaction) -> None:
    await interaction.response.send_message("hello world")


bot.run(TOKEN)
