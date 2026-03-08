import discord
from discord.ext import tasks, commands
import os
from dotenv import load_dotenv

# 1. Nạp biến môi trường từ file .env (nếu chạy máy cục bộ) 
# hoặc từ cấu hình của hosting
load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')

# 2. Cấu hình Intents (Quyền hạn của bot)
intents = discord.Intents.default()
intents.message_content = True 
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

# 3. Tự động nhắn tin định kỳ
# Lưu ý: Discord rất ghét spam. Nên để tối thiểu 60 giây hoặc hơn.
@tasks.loop(seconds=2) 
async def auto_message():
    # ID kênh của bạn (Đảm bảo bot có quyền gửi tin vào kênh này)
    CHANNEL_ID = 1467409024457904130 
    channel = bot.get_channel(CHANNEL_ID)
    
    if channel:
        try:
            await channel.send("🤖 **Thông báo tự động:** Chúc mọi người một ngày làm việc hiệu quả!")
        except Exception as e:
            print(f"Lỗi khi gửi tin nhắn: {e}")

# 4. Tự động phản hồi tin nhắn
@bot.event
async def on_message(message):
    # Không trả lời chính mình hoặc các bot khác
    if message.author.bot:
        return

    msg_content = message.content.lower()

    if "hello" in msg_content or "chào" in msg_content:
        await message.channel.send(f"Chào {message.author.mention}! Bot đã sẵn sàng phục vụ. 🚀")
    
    # Giúp các lệnh prefix (!) vẫn hoạt động
    await bot.process_commands(message)

# 5. Sự kiện khi bot online
@bot.event
async def on_ready():
    print(f'---')
    print(f'Bot đã Online: {bot.user.name}')
    print(f'ID: {bot.user.id}')
    print(f'---')
    
    # Kiểm tra nếu loop chưa chạy thì mới bắt đầu
    if not auto_message.is_running():
        auto_message.start()

# 6. Khởi chạy bot
if TOKEN:
    bot.run(TOKEN)
else:
    print("LỖI: Bạn chưa cấu hình DISCORD_TOKEN trong phần Variables/Môi trường!")
