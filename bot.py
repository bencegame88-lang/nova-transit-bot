import os
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True
intents.voice_states = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Belépve mint: {bot.user}")

@bot.command()
async def join(ctx):
    if not ctx.author.voice or not ctx.author.voice.channel:
        await ctx.send("Előbb lépj be egy voice-csatornába.")
        return
    channel = ctx.author.voice.channel
    if ctx.voice_client:
        await ctx.voice_client.move_to(channel)
    else:
        await channel.connect()
    await ctx.send(f"Nova Ops csatlakozott: **{channel.name}**")

@bot.command()
async def leave(ctx):
    if ctx.voice_client:
        await ctx.voice_client.disconnect()
        await ctx.send("Nova Ops kilépett.")
    else:
        await ctx.send("Nem vagyok voice-csatornában.")

@bot.command()
async def meeting(ctx, részleg: str, *, téma: str = "Napi státusz"):
    embed = discord.Embed(
        title=f"Meeting elindítva — {részleg}",
        description=f"**Téma:** {téma}\n**Indította:** {ctx.author.mention}",
        color=0x2B6CB0,
    )
    await ctx.send(embed=embed)

bot.run(os.getenv("DISCORD_TOKEN"))
