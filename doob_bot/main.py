import logging

import discord
import requests
from discord.ext import commands
from discord.ext.commands.context import Context

from doob_bot.config import BOT_TOKEN
from doob_bot.embeds import (
    get_best_run_embed,
    get_char_info_embed,
    get_highest_run_embed,
    get_ioscore_embed,
)
from doob_bot.models import CommandCharacterData
from doob_bot.raider_io.service import (
    get_best_run_data,
    get_character_info_data,
    get_highest_run_data,
    get_ioscore_data,
)

LOGGER = logging.getLogger(__name__)
INTENTS = discord.Intents.default()
INTENTS.message_content = True
BOT = commands.Bot(command_prefix="#", intents=INTENTS)


@BOT.event
async def on_ready() -> None:
    """Prints to console when bot is running successfully."""
    if BOT.user is not None:
        LOGGER.info(f"{BOT.user.name} Is Running. ID: {BOT.user.id}")


@BOT.command()
async def info(
    ctx: Context[commands.Bot],
    char_name: str,
    realm: str,
    region: str | None = None,
) -> None:
    try:
        LOGGER.info(f"{char_name} {realm} {region}")
        character_info = get_character_info_data(
            CommandCharacterData(char_name, realm, region or "us")
        )
        embed = get_char_info_embed(character_info)
        await ctx.send(embed=embed)
    except (requests.RequestException, KeyError, TypeError, ValueError) as e:
        LOGGER.error(e)
        await ctx.send("Oops, something happened")


@BOT.command()
async def ioscore(
    ctx: Context[commands.Bot],
    char_name: str,
    realm: str,
    region: str | None = None,
) -> None:
    try:
        LOGGER.info(f"{char_name} {realm} {region}")
        ioscore_info = get_ioscore_data(
            CommandCharacterData(char_name, realm, region or "us")
        )
        embed = get_ioscore_embed(ioscore_info)
        await ctx.send(embed=embed)
    except (requests.RequestException, KeyError, TypeError, ValueError) as e:
        LOGGER.error(e)
        await ctx.send("Oops, something happened")


@BOT.command()
async def best(
    ctx: Context[commands.Bot],
    char_name: str,
    realm: str,
    region: str | None = None,
) -> None:
    try:
        LOGGER.info(f"{char_name} {realm} {region}")
        best_run_data = get_best_run_data(
            CommandCharacterData(char_name, realm, region or "us")
        )
        embed = get_best_run_embed(best_run_data)
        await ctx.send(embed=embed)
    except (requests.RequestException, KeyError, TypeError, ValueError) as e:
        LOGGER.error(e)
        await ctx.send("Oops, something happened")


@BOT.command()
async def highest(
    ctx: Context[commands.Bot],
    char_name: str,
    realm: str,
    region: str | None = None,
) -> None:
    try:
        LOGGER.info(f"{char_name} {realm} {region}")
        highest_run_data = get_highest_run_data(
            CommandCharacterData(char_name, realm, region or "us")
        )
        embed = get_highest_run_embed(highest_run_data)
        await ctx.send(embed=embed)
    except (requests.RequestException, KeyError, TypeError, ValueError) as e:
        LOGGER.error(e)
        await ctx.send("Oops, something happened")


def main() -> None:
    if not BOT_TOKEN:
        LOGGER.error("No bot token found, exiting...")
        return
    BOT.run(BOT_TOKEN)


if __name__ == "__main__":
    main()
