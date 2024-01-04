from discord.ext import commands
import discord
import aiCode

BOT_TOKEN = "REDACTED_DISCORD_TOKEN"
CHANNEL_ID = 1191588673733529680

message = ""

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
    playVC()

@bot.command()
async def playVC(ctx):
    voicechannel = discord.utils.get(ctx.guild.channels, name='queue')
    vc = await voicechannel.connect()
    vc.play(discord.FFmpegPCMAudio("response.mp3"), after=lambda e: print('done', e))

@bot.command()
async def join(ctx):
    author = ctx.message.author
    channel = author.voice.channel
    await channel.connect()
    print("i'm in the voice channel")


@bot.command()
async def leave(ctx):
    await ctx.voice_client.disconnect()
    print("i'm out of the voice channel")

@bot.command()
async def stop(ctx):
    await exit()

bot.run(BOT_TOKEN)