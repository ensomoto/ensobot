# ensobot
ensobot Discord bot

## Quick start

1. Create a Discord application and bot in the Discord Developer Portal.
2. Copy your bot token.
3. In PowerShell, set your token:

```powershell
$env:DISCORD_BOT_TOKEN="your-token-here"
```

4. Install dependencies:

```powershell
pip install -r requirements.txt
```

5. Run the bot:

```powershell
python bot.py
```

In your Discord server, type:

```text
/hello
```

The bot replies with:

```text
hello world
```

If slash commands do not appear, make sure:
- You invited the bot with the `applications.commands` scope.
- The bot is online and you restarted it after code changes.
- You wait a minute for global slash command propagation.
