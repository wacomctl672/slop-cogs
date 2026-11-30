import json
from pathlib import Path

from .fubuki import Fubuki # irgendwo in der Mitte hab ich von zweifach identischem zu einem mit klein und einem mit groß gewechselt

with open(Path(__file__).parent / "info.json") as fp:
    __red_end_user_data_statement__ = json.load(fp)["end_user_data_statement"]

async def setup(bot):
    cog = Fubuki(bot)
    await bot.add_cog(cog)
