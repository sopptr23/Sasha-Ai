from discord.ext import commands
from discord.ext import voice_recv
import discord
import openai
import aiCode
import time
import asyncio
import speech_recognition as sr
from openai import OpenAI
import base64

BOT_TOKEN = "REDACTED_DISCORD_TOKEN"
client = OpenAI(api_key = "REDACTED_OPENAI_KEY")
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

@bot.command()
async def listen(ctx):
    if ctx.voice_client.is_connected():
        await ctx.send("I'm listening to your voice! Please start speaking.")
        
        # Use SpeechRecognition to recognize speech
        r = sr.Recognizer()

        async def recognition_task():
            try:
                with sr.Microphone() as source:
                    print("Say something!")
                    audio = r.listen(source, timeout=8)
                    audio_data = audio.get_wav_data()

                    # Encode audio data to base64
                    audio_base64 = base64.b64encode(audio_data).decode("utf-8")

                    # Use the OpenAI Whisper API for transcription
                    transcript = openai.chat.completions.create(
                        model="whisper-1",
                        audio=audio_base64,
                        engine="davinci",
                        content_type="audio/wav",
                    )
                    
                    t = transcript['choices'][0]['text'].strip()
                    await ctx.send(f"You said: {t}")

            except sr.UnknownValueError:
                await ctx.send("Whisper could not understand audio")
            except sr.RequestError as e:
                await ctx.send(f"Could not request results from Whisper: {e}")
            finally:
                # Disconnect from the voice channel
                await ctx.voice_client.disconnect()

        # Run the recognition task asynchronously
        await asyncio.create_task(recognition_task())

    else:
        await ctx.send("I'm not in a voice channel. Use !join first.")

@bot.command()
async def listens(ctx):
    if ctx.author.voice:
        channel = ctx.author.voice.channel
        voice_channel = await channel.connect(cls=voice_recv.VoiceRecvClient)
        voice_client = voice_channel


    else:
        await ctx.send("Not in a Voice Channel")
    

bot.run(BOT_TOKEN)