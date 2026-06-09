import discord
from discord.ext import commands
import os
from dotenv import load_dotenv

load_dotenv()

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

COGS = ["cogs.abnormalities", "cogs.moderation", "cogs.fun"]

@bot.event
async def on_ready():
    print(f"[Lobotomy Corp] {bot.user} has connected. The facility is operational.")
    await bot.change_presence(
        activity=discord.Game(name="Managing abnormalities | !help")
    )

@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("❌ **Access Denied.** You lack the clearance for this action.")
    elif isinstance(error, commands.MemberNotFound):
        await ctx.send("❌ **Agent not found.** Check the name and try again.")
    elif isinstance(error, commands.CommandOnCooldown):
        await ctx.send(f"⏳ **Cooldown active.** Try again in `{error.retry_after:.1f}s`.")
    elif isinstance(error, commands.MissingRequiredArgument):
        await ctx.send(f"❌ **Missing argument:** `{error.param.name}`. Use `!help {ctx.command}` for usage.")
    else:
        raise error

async def main():
    async with bot:
        for cog in COGS:
            await bot.load_extension(cog)
            print(f"  Loaded: {cog}")
        await bot.start(os.getenv("DISCORD_TOKEN"))

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
