import discord
import feedparser
from dotenv import load_dotenv
import os
from discord.ext import commands,tasks
load_dotenv()
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)
Last_Video_File="last_video_file.txt"
DC_TOKEN = os.getenv("DISCORD_TOKEN")
RSS_URL = os.getenv("YOUTUBE_RSS")
DISCORD_CHANNEL_ID = int(os.getenv("DISCORD_CHANNEL_ID"))
@bot.event
async def on_ready():
    print("Gotowy")
    if not check_new_video.is_running():
        check_new_video.start()

def get_video():
    feed = feedparser.parse(RSS_URL)
    if not feed.entries:
        return None
    entry = feed.entries[0]
    title = entry.title
    link = entry.link
    video_id = entry.yt_videoid
    return title, link, video_id

def save_last_video(video_id):
    with open(Last_Video_File,'w',encoding="utf8") as f:
        f.write(video_id)

def load_last_video_id():
    try:
        with open(Last_Video_File,'r',encoding="utf8") as f:
            return f.read().strip()
    except FileNotFoundError:
        return None

@tasks.loop(minutes=1)
async def check_new_video():
    channel = bot.get_channel(DISCORD_CHANNEL_ID)
    film = get_video()
    if film is None:
        return
    title, link,video_id = film
    last_video_id=load_last_video_id()
    if last_video_id is None:
        save_last_video(video_id)
        print("Zapisano pierwszy film startowy.")
        return
    if video_id != last_video_id:
        save_last_video(video_id)
        if channel is not None:
            await channel.send(f"@everyone Siemanko! Zapraszam do oglądania :)\n{title}\n{link}")
bot.run(DC_TOKEN)