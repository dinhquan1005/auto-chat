import discord
from discord.ext import tasks, commands
import asyncio

# Cấu hình Intents
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

# 1. Tự động nhắn tin theo định kỳ (ví dụ: mỗi 1 tiếng)
@tasks.loop(seconds=10) 
async def auto_message():
    channel = bot.get_channel(1467409024457904130) # Thay bằng ID kênh của bạn
    if channel:
        await channel.send("Đây là tin nhắn tự động mỗi giờ! 🤖")

# 2. Tự động phản hồi khi có người nhắn tin
@bot.event
async def on_message(message):
    # Tránh việc bot tự trả lời chính nó
    if message.author == bot.user:
        return

    if "hello" in message.content.lower():
        await message.channel.send(f"Chào {message.author.name}! Chúc bạn ngày mới tốt lành.")
    
    # Quan trọng: Dòng này giúp các lệnh (commands) vẫn hoạt động
    await bot.process_commands(message)

@bot.event
async def on_ready():
    print(f'Đã đăng nhập thành công: {bot.user.name}')
    auto_message.start() # Bắt đầu vòng lặp gửi tin nhắn tự động

# Thay 'YOUR_TOKEN_HERE' bằng token bạn lấy ở Bước 1
bot.run('DISCORD_TOKEN')
