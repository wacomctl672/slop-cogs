import asyncio
import aiohttp
import discord
from redbot.core import Config, commands, checks
from redbot.core.utils.chat_formatting import pagify
from discord.ext import tasks
from datetime import datetime, timezone, timedelta
import logging


class Fubuki(commands.Cog):
    def __init__(self, bot):
            self.bot = bot
            self.session = aiohttp.ClientSession()

    async def cog_unload(self):
        await self.session.close()

    @commands.command(aliases=["fub"])
    @commands.guild_only()
    async def fubuki(self, ctx):
        url = "https://danbooru.donmai.us/posts.json" # https://danbooru.donmai.us/posts?tags=help%3Aapi
        headers = {"User-Agent": "fubuki/1.0"} # wird schon was
        params = {"tags": "shirakami_fubuki rating:general", "limit": 1, "random": "true"} # die coolen Leute markieren ideen mit TODO also mach ich das auch, das hardcoded aktuell rating:general, aber check mit nsfw channel, seperater command?
        async with self.session.get(url, headers=headers, params=params) as resp:
            if resp.status != 200: # falls nicht durchgeht
                return await ctx.send(f"HTTP {resp.status}") # dann error schicken
            data = await resp.json()
            image= data[0].get("file_url")
        await ctx.send(image)
