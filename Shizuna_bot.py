import discord
from discord.ext import commands
import os
from dotenv import load_dotenv

# Membaca isi file .env
load_dotenv()

# Ambil token dari environment
token = os.getenv("TOKEN")
print("Token terbaca:", token)

# Cek apakah token ada
if not token:
    print("❌ Token tidak ditemukan. Cek file .env dan pastikan pakai TOKEN=")
else:
    # Setup intents
    intents = discord.Intents.default()
    intents.message_content = True
    intents.members = True

    # Buat bot dengan prefix !
    bot = commands.Bot(command_prefix="!", intents=intents)

    # Event saat bot berhasil login
    @bot.event
    async def on_ready():
        print(f"✅ Berhasil cuy {bot.user}")

    # Command halo
    @bot.event
    async def halo(ctx):
        await ctx.send("Halo juga, om!")

    # Command kapan main roblox?
    @bot.event
    async def on_message(message):
      if message.author == bot.user:
        return
         
      if "main roblox" in message.content.lower():
         await message.channel.send("kapan kapan aja gk sih")
  
      await bot.process_commands(message)
 
    #pertanyaan personal 
    @bot.event 
    async def on_message(message):
      if message.author == bot.user:
        return

      if "halo shizuna chan" in message.content.lower():
          await message.channel.send("halo sayang🥰")

      await bot.process_commands(message)
  
    # Jalankan bot
    try:
        bot.run(token)
    except Exception as e:
        print("❌ Gagal coba lagi:", e)
