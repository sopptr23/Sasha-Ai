from discord.ext import commands
import discord
import aiCode

BOT_TOKEN = "REDACTED_DISCORD_TOKEN"
CHANNEL_ID = 1191588673733529680

bot = commands.Bot(command_prefix="!", intents=discord.Intents.all())

@bot.event
async def on_ready():
    print("Hello! Sasha bot is ready!")
    channel = bot.get_channel(CHANNEL_ID)
    await channel.send("Hello! Sasha Bot is ready!")

@bot.command()
async def Sasha(ctx, arg):
    message = aiCode.chat(arg)
    await ctx.send(message)

@bot.command()
async def stop(ctx):
    await exit()

bot.run(BOT_TOKEN)