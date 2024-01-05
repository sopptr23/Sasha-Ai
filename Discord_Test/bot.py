from discord.ext import commands
import discord
import aiCode
import time
import asyncio

BOT_TOKEN = "REDACTED_DISCORD_TOKEN"
CHANNEL_ID = 1191588673733529680

rows, cols = (1, 1)

memory = [[0 for i in range(cols)] for j in range(rows)]


bot = commands.Bot(command_prefix=["!","/"], intents=discord.Intents.all())

@bot.event
async def on_ready():
    print("Hello! Sasha bot is ready!")
    channel = bot.get_channel(CHANNEL_ID)
    await channel.send("Hello! Sasha Bot is ready!")

@bot.command(pass_context = True , aliases=['sasha', 's'])
async def Sasha(ctx, *, arg):
    # grab the user who sent the command
    user=ctx.message.author
    voice_channel=bot.get_channel(1171181337206591521)
    channel=None

    global memory

    for item in memory:
        if item[0] == 0:
            item[0] = str(user)

    #OpenAI message generator
    message = aiCode.chat(arg, row)

    # only play music if user is in a voice channel
    if voice_channel!= None:
        if ctx.voice_client is not None:
            vc = ctx.voice_client
        elif voice_channel is not None and user.voice is not None and user.voice.channel is not None:
            channel = user.voice.channel
            vc = await channel.connect()
            await bot.get_channel(CHANNEL_ID).send('User is in channel: ' + str(bot.get_channel(1171181337206591521)))
        else:
            await bot.get_channel(CHANNEL_ID).send("User is not in Voice chat")
            return
        
        # create StreamPlayer
        await ctx.send(message)
        vc.play(discord.FFmpegPCMAudio("response.mp3"), after=lambda e: print("done", e))
        
        while vc.is_playing():
            await asyncio.sleep(1)

        # disconnect after the player has finished
        vc.stop()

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