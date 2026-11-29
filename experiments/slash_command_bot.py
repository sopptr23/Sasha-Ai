import discord
from discord.ext import commands
from discord_slash import SlashCommand

bot = commands.Bot(command_prefix="!")
slash = SlashCommand(bot, sync_commands=True)

@bot.command()
async def join(ctx):
    channel = ctx.author.voice.channel
    await channel.connect()

@bot.slash_command(name="join", description="Join the user's voice channel")
async def _join(ctx):
    channel = ctx.author.voice.channel
    await channel.connect()
    await ctx.send(f"Joined {channel.name}")

bot.run("YOUR_BOT_TOKEN")