from typing import Optional
from typing import Deque
from collections import deque
import asyncio
import yt_dlp
import discord
from discord.ext import commands
from discord import app_commands

class Client(commands.Bot):
    async def on_ready(self):
        print(f'Logged on as {self.user}!')

        try:
            guild = discord.Object(id=1404845939402735616)
            synced = await self.tree.sync(guild=guild)
            print(f'Synced {len(synced)} commands to guild {guild.id}')

        except Exception as e:
            print(f'Error syncing commands: {e}')


    async def on_message(self, message):
        if message.author == self.user:
            return

        if message.content.startswith('hello'):
            await message.channel.send(f'Hi there {message.author}')


    async def on_reaction_add(self, reaction, user):
        if user.bot:
            return
        
        guild = reaction.message.guild

        if not guild:
            return
        
        if hasattr(self, "colour_role_message_id") and reaction.message.id != self.colour_role_message_id:
            return
        
        emoji = str(reaction.emoji)

        reaction_role_map = {
            '❤️': 'Red',
            '💙': 'Blue',
            '💚': 'Green',
            '💛': 'Yellow',
            '🧡': 'Orange'
        }

        if emoji in reaction_role_map:

            role_name = reaction_role_map[emoji]
            role = discord.utils.get(guild.roles, name=role_name)

            if role and user:
                await user.add_roles(role)
                print(f"Assigned {role_name} to {user}")

    async def on_reaction_remove(self, reaction, user):
        if user.bot:
            return
        
        guild = reaction.message.guild

        if not guild:
            return
        
        if hasattr(self, "colour_role_message_id") and reaction.message.id != self.colour_role_message_id:
            return
        
        emoji = str(reaction.emoji)

        reaction_role_map = {
            '❤️': 'Red',
            '💙': 'Blue',
            '💚': 'Green',
            '💛': 'Yellow',
            '🧡': 'Orange'
        }

        if emoji in reaction_role_map:

            role_name = reaction_role_map[emoji]
            role = discord.utils.get(guild.roles, name=role_name)

            if role and user:
                await user.remove_roles(role)
                print(f"Removed {role_name} from {user}")



intents = discord.Intents.default()
intents.message_content = True
intents.reactions = True
intents.guilds = True
intents.members = True
client = Client(command_prefix = "!", intents=intents)


GUILD_ID = discord.Object(id=1404845939402735616)

@client.tree.command(name="colourroles", description="Create a message that lets users pick a colour role", guild=GUILD_ID)
async def colour_roles(interaction: discord):
    # Check admin
    if not interaction.user.guild_permissions.administrator:
        await interaction.respond.send_message("You must be an admin to run this command", ephemeral=True)
        return
    
    await interaction.response.defer(ephemeral=True)
    
    description = (
        "React to this message to get you color role!\n\n"
        "❤️   Red\n"
        "💙   Blue\n"
        "💚   Green\n"
        "💛   Yellow\n"
        "🧡   Orange\n"
    )
    
    embed = discord.Embed(title="Pick your colour!", description=description, color=discord.Color.blurple())
    message = await interaction.channel.send(embed=embed)

    emojis = ['❤️', '💙', '💚', '💛', '🧡']

    for emoji in emojis:
        await message.add_reaction(emoji)

    client.colour_role_message_id = message.id

    await interaction.followup.send("Colour role message created!", ephemeral=True)




@client.tree.command(name="hello", description="Say hello!", guild=GUILD_ID)
async def sayHello(interaction: discord.Interaction):
    await interaction.response.send_message("Hi there!")

@client.tree.command(name="printer", description="I will print whatever you give me!", guild=GUILD_ID)
async def printer(interaction: discord.Interaction, printer: str):
    await interaction.response.send_message(printer)

@client.tree.command(name="embed", description="Embed demo!", guild=GUILD_ID)
async def printer(interaction: discord.Interaction):
    embed = discord.Embed(title="I am a Title", url="https://www.youtube.com/watch?v=KHQ2MaDbx5I", description="I am the description", color=discord.Color.red())
    embed.set_thumbnail(url="https://imgur.com/gi9EQb0.png")
    embed.add_field(name="Field 1 Title", value="This is my first ever discord bot!", inline=False)
    embed.add_field(name="Field 2 Title", value="Enjoy!", inline=True)
    embed.add_field(name="Field 3 Title", value="Enjoy!", inline=True)
    embed.set_footer(text="This is the footer!")
    embed.set_author(name=interaction.user.name, url="https://www.youtube.com/watch?v=KHQ2MaDbx5I",icon_url="https://imgur.com/gi9EQb0.png")
    await interaction.response.send_message(embed=embed)


class View(discord.ui.View):
    @discord.ui.button(label="Click me!", style=discord.ButtonStyle.red, emoji="👋")
    async def button_callback(self, button, interaction):
        await button.response.send_message("You have clicked the button!")

    @discord.ui.button(label="2nd Button", style=discord.ButtonStyle.blurple, emoji="😂")
    async def two_button_callback(self, button, interaction):
        await button.response.send_message("This is the second button!")

    @discord.ui.button(label="3rd Button", style=discord.ButtonStyle.green, emoji="👻")
    async def three_button_callback(self, button, interaction):
        await button.response.send_message("This is the third button!")


@client.tree.command(name="button", description="Displaying a button", guild=GUILD_ID)
async def myButton(interaction: discord.Interaction):
    await interaction.response.send_message(view=View())    


class Menu(discord.ui.Select):
    def __init__(self):
        options = [
            discord.SelectOption(
                label="Option 1",
                description="This is option 1",
                emoji="👋"
            ),

            discord.SelectOption(
                label="Option 2",
                description="This is option 2",
                emoji="😂"
            ),

            discord.SelectOption(
                label="Option 3",
                description="This is option 3",
                emoji="👻"
            )
        ]

        super().__init__(placeholder="Please choose an option", min_values=1, max_values=1, options=options)

    async def callback(self,interaction: discord.Interaction):
        if self.values[0] == "Option 1":
            await interaction.response.send_message("Yayy you've picked option 1")

        elif self.values[0] == "Option 2":
            await interaction.response.send_message("This is now option 2")

        elif self.values[0] == "Option 3":
            await interaction.response.send_message("This is the last option!")

FFMPEG_OPTS = {
    "before_options": "-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5",
    "options": "-vn"
}

def get_chill_channel(guild: discord.Guild) -> Optional[discord.VoiceChannel]:
    return discord.utils.find(
        lambda c: isinstance(c, discord.VoiceChannel) and c.name.lower() == "chill",
        guild.channels
    )
         
# make the bot join the voice channel named chill
@client.tree.command(name="join", description="Join the chill voice channel (or your current one)", guild=GUILD_ID)
async def join(interaction: discord.Interaction):
    await interaction.response.defer(ephemeral=True, thinking=True)

    guild = interaction.guild
    if not guild:
        await interaction.followup.send("This must be used in a server.", ephemeral=True)
        return

    channel = get_chill_channel(guild)
    if channel is None:
        # fallback: the user's current VC
        state = interaction.user.voice
        if not state or not state.channel:
            await interaction.followup.send("No **chill** channel found, and you’re not in a voice channel.", ephemeral=True)
            return
        channel = state.channel  # type: ignore[assignment]

    vc = guild.voice_client
    try:
        if vc and vc.channel != channel:
            await vc.move_to(channel)
        elif not vc:
            await channel.connect(self_deaf=True)
        await interaction.followup.send(f"Joined **{channel.name}**.")
    except discord.ClientException as e:
        await interaction.followup.send(f"Could not join: {e}", ephemeral=True)
# make the bot play music after the message "play <url>"
# Simple per-guild queue
queues: dict[int, Deque[str]] = {}

def get_or_make_queue(guild_id: int) -> Deque[str]:
    q = queues.get(guild_id)
    if q is None:
        q = deque()
        queues[guild_id] = q
    return q

def ytdlp_get_stream(url: str) -> tuple[str, str]:
    """Return (stream_url, title) for the given URL using yt-dlp."""
    ydl_opts = {
        "format": "bestaudio/best",
        "quiet": True,
        "nocheckcertificate": True,
        "skip_download": True,
        "noplaylist": True,
        "default_search": "ytsearch",
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)
        if "entries" in info:
            info = info["entries"][0]
        stream_url = info.get("url")
        title = info.get("title") or "Unknown"
        if not stream_url:
            raise RuntimeError("No stream URL found")
        return stream_url, title

async def ensure_in_chill(interaction: discord.Interaction) -> Optional[discord.VoiceClient]:
    guild = interaction.guild
    if not guild:
        await (interaction.followup.send if interaction.response.is_done() else interaction.response.send_message)(
            "This must be used in a server.", ephemeral=True
        )
        return None
    channel = get_chill_channel(guild)
    vc = guild.voice_client

    # If there's a chill channel, prefer it; otherwise fall back to user's VC.
    target = channel
    if target is None:
        state = interaction.user.voice
        target = state.channel if state and state.channel else None

    if target is None:
        await (interaction.followup.send if interaction.response.is_done() else interaction.response.send_message)(
            "Join a voice channel (or create **chill**) and try again.", ephemeral=True
        )
        return None

    try:
        if vc and vc.channel != target:
            await vc.move_to(target)
        elif not vc:
            vc = await target.connect(self_deaf=True)
        return vc
    except Exception as e:
        await (interaction.followup.send if interaction.response.is_done() else interaction.response.send_message)(
            f"Couldn’t connect: {e}", ephemeral=True
        )
        return None

def play_next(guild: discord.Guild, vc: discord.VoiceClient):
    q = queues.get(guild.id)
    if not q or not q:
        return
    url = q.popleft()

    try:
        stream_url, _title = ytdlp_get_stream(url)
        audio = discord.FFmpegPCMAudio(stream_url, **FFMPEG_OPTS)
    except Exception as e:
        print(f"[play_next] load failed: {e}")
        return play_next(guild, vc)

    def after(_err: Optional[Exception]):
        if _err:
            print(f"[voice after] Error: {_err}")
        if vc.guild and vc.is_connected():
            play_next(vc.guild, vc)

    vc.play(audio, after=after)

@client.tree.command(name="play", description="Play music from a URL (prefers chill)", guild=GUILD_ID)
async def play(interaction: discord.Interaction, url: str):
    # prep can take >3s → defer first
    await interaction.response.defer(thinking=True)

    vc = await ensure_in_chill(interaction)
    if not vc:
        return

    q = get_or_make_queue(interaction.guild.id)
    start_now = not vc.is_playing() and not vc.is_paused()
    q.append(url)

    if start_now:
        first = q.popleft()
        try:
            loop = asyncio.get_running_loop()
            stream_url, title = await loop.run_in_executor(None, ytdlp_get_stream, first)
            source = discord.FFmpegPCMAudio(stream_url, **FFMPEG_OPTS)

            def after(err: Optional[Exception]):
                if err:
                    print(f"[voice after] Error: {err}")
                if vc.guild and vc.is_connected():
                    play_next(vc.guild, vc)

            vc.play(source, after=after)
            await interaction.followup.send(f"▶️ Now playing: **{title}**")
        except Exception as e:
            await interaction.followup.send(f"Couldn’t play that: `{e}`", ephemeral=True)
    else:
        await interaction.followup.send("➕ Added to queue. I’m already playing something.")

@client.tree.command(name="skip", description="Skip the current track", guild=GUILD_ID)
async def skip(interaction: discord.Interaction):
    await interaction.response.defer(ephemeral=True)
    vc = interaction.guild.voice_client if interaction.guild else None
    if not vc or not vc.is_connected():
        await interaction.followup.send("Not connected.", ephemeral=True)
        return
    if vc.is_playing() or vc.is_paused():
        vc.stop()  # triggers after() → play_next
        await interaction.followup.send("⏭️ Skipped.", ephemeral=True)
    else:
        await interaction.followup.send("Nothing is playing.", ephemeral=True)

@client.tree.command(name="stop", description="Stop playback and clear the queue", guild=GUILD_ID)
async def stop(interaction: discord.Interaction):
    await interaction.response.defer(ephemeral=True)
    vc = interaction.guild.voice_client if interaction.guild else None
    if vc and vc.is_connected():
        q = get_or_make_queue(interaction.guild.id)
        q.clear()
        vc.stop()
        await interaction.followup.send("⏹️ Stopped and cleared the queue.", ephemeral=True)
    else:
        await interaction.followup.send("Not connected.", ephemeral=True)

# make the bot leave the voice channel
@client.tree.command(name="leave", description="Leave a voice channel", guild=GUILD_ID)
async def leave(interaction: discord.Interaction):
    if interaction.guild.voice_client:
        await interaction.guild.voice_client.disconnect()
        await interaction.response.send_message("Left the voice channel!")
    else:
        await interaction.response.send_message("I am not in a voice channel!", ephemeral=True)



class MenuView(discord.ui.View):
    def __init__(self):
        super().__init__()
        self.add_item(Menu())



@client.tree.command(name="menu", description="Displaying a drop down menu", guild=GUILD_ID)
async def myMenu(interaction: discord.Interaction):
    await interaction.response.send_message(view=MenuView())






client.run('MTQwNTA2ODkyMDM5MzgzMDQ2Mg.GSs-Gs.HgtacHD3M8khipbVRz_0x0oHTwkeZHS321MdxA')
