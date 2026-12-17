import datetime
from collections.abc import Mapping
from dataclasses import asdict
from typing import Any

import discord
from discord.embeds import Embed

from doob_bot.models import BestRunData, CharacterInfoData, HighestRunData, IoscoreData


def _get_base_embed() -> Embed:
    embed = Embed(
        title="Doob Bot",
        colour=discord.Colour(0x52472B),
        url="https://github.com/onnenon/doob_bot",
        description="A simple Discord bot for getting Raider.io Data\n",
        timestamp=datetime.datetime.now(datetime.UTC),
    )
    embed.set_footer(text=("-" * 115))
    return embed


def _add_dict_embed_field(
    em: Embed, k: str, v: Mapping[str, Any], inline: bool = True
) -> None:
    """Helper function to add dict to embed object with some formatting.

    Args:
        em: Embed object to add fields to.
        k: Key for the dict.
        v: The dict itself.
        inline: Whether the embed field should be displayed inline.
    """
    v_string = ""
    for key, value in v.items():
        v_string += f"{key.capitalize().replace('_', ' ')}: {value}\n"
    em.add_field(
        name=f"{k.capitalize().replace('_', ' ')}", value=v_string, inline=inline
    )


def get_char_info_embed(character_info: CharacterInfoData) -> Embed:
    embed = _get_base_embed()
    item_level = character_info.gear.get("item_level_equipped")
    gear_score = str(item_level) if item_level is not None else "Unknown"
    guild_name = (
        character_info.guild.name if character_info.guild is not None else "None"
    )

    embed.set_thumbnail(url=character_info.thumbnail_url)
    embed.add_field(name="Name", value=character_info.name)
    embed.add_field(name="Class", value=character_info.class_.value)
    embed.add_field(name="Active Spec", value=character_info.active_spec_name)
    embed.add_field(name="Region", value=character_info.region.value)
    embed.add_field(name="Realm", value=character_info.realm)
    embed.add_field(name="Faction", value=character_info.faction.value)
    embed.add_field(name="Gear Score", value=gear_score)
    embed.add_field(name="Guild", value=guild_name)
    embed.add_field(name="Profile Url", value=character_info.profile_url, inline=False)

    return embed


def get_ioscore_embed(ioscore_data: IoscoreData) -> Embed:
    embed = _get_base_embed()

    embed.set_thumbnail(url=ioscore_data.thumbnail_url)
    embed.add_field(name="Name", value=ioscore_data.name)
    embed.add_field(name="Class", value=ioscore_data.class_.value)
    embed.add_field(name="Active Spec", value=ioscore_data.active_spec_name)
    embed.add_field(name="Realm", value=ioscore_data.realm)
    _add_dict_embed_field(
        embed,
        "Mythic Plus Scores",
        asdict(ioscore_data.mythic_plus_scores),
        inline=False,
    )

    return embed


def get_best_run_embed(best_run_data: BestRunData) -> Embed:
    embed = _get_base_embed()

    embed.set_thumbnail(url=best_run_data.thumbnail_url)
    embed.add_field(name="Name", value=best_run_data.name)
    embed.add_field(name="Class", value=best_run_data.class_.value)
    embed.add_field(name="Active Spec", value=best_run_data.active_spec_name)
    embed.add_field(name="Realm", value=best_run_data.realm)
    return embed


def get_highest_run_embed(highest_run_data: HighestRunData) -> Embed:
    embed = _get_base_embed()

    embed.set_thumbnail(url=highest_run_data.thumbnail_url)
    embed.add_field(name="Name", value=highest_run_data.name)
    embed.add_field(name="Class", value=highest_run_data.class_.value)
    embed.add_field(name="Active Spec", value=highest_run_data.active_spec_name)
    embed.add_field(name="Realm", value=highest_run_data.realm)
    return embed
