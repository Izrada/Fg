import discord
import requests
import asyncio

TOKEN = "OVDE_STAVI_TVOJ_DISCORD_BOT_TOKEN"
CHANNEL_ID = 123456789012345678  # zameni sa ID-jem kanala
FIVEM_ENDPOINT = "http://play.balkanvortex.com:30120/players.json"
TARGET_PLAYER = "SergentMajor"

intents = discord.Intents.default()
client = discord.Client(intents=intents)

player_online = False

async def check_server():
    global player_online
    await client.wait_until_ready()
    channel = client.get_channel(CHANNEL_ID)

    while not client.is_closed():
        try:
            response = requests.get(FIVEM_ENDPOINT, timeout=5)
            players = response.json()
            names = [p["name"] for p in players if "name" in p]

            if TARGET_PLAYER in names:
                if not player_online:
                    await channel.send(f"🟢 **{TARGET_PLAYER}** je upravo ušao na server!")
                    player_online = True
            else:
                if player_online:
                    await channel.send(f"🔴 **{TARGET_PLAYER}** je napustio server.")
                    player_online = False

        except Exception as e:
            print(f"Greška pri proveri servera: {e}")

        await asyncio.sleep(30)  # proverava svakih 30 sekundi

@client.event
async def on_ready():
    print(f"Bot ulogovan kao {client.user}")

client.loop.create_task(check_server())
client.run(TOKEN)
