import asyncio
from unittest.mock import AsyncMock, MagicMock, patch

import requests

import doob_bot.config
import doob_bot.embeds
import doob_bot.main
import doob_bot.models
import doob_bot.raider_io.service
from doob_bot.main import BOT, best, highest, info, ioscore
from doob_bot.models import (
    BestRunData,
    CharacterInfoData,
    CommandCharacterData,
    Guild,
    HighestRunData,
    IoscoreData,
    MythicPlusScores,
    WowClass,
    WowFaction,
    WowRegion,
)


def test_modules_importable() -> None:
    assert doob_bot.config is not None
    assert doob_bot.embeds is not None
    assert doob_bot.main is not None
    assert doob_bot.models is not None
    assert doob_bot.raider_io.service is not None


def test_bot_configuration() -> None:
    assert BOT.command_prefix == "#"
    assert BOT.intents.message_content is True
    command_names = {cmd.name for cmd in BOT.commands}
    assert {"info", "ioscore", "best", "highest"}.issubset(command_names)


def test_info_command_defaults_region_to_us() -> None:
    ctx = MagicMock()
    ctx.send = AsyncMock()
    char_info = CharacterInfoData(
        name="Thrall",
        realm="area-52",
        class_=WowClass.SHAMAN,
        active_spec_name="Enhancement",
        thumbnail_url="https://example.com/thumb.jpg",
        region=WowRegion.US,
        faction=WowFaction.HORDE,
        gear={"item_level_equipped": 620},
        guild=Guild(name="Earthen Ring", realm="area-52"),
        profile_url="https://raider.io/characters/us/area-52/Thrall",
    )

    with patch(
        "doob_bot.main.get_character_info_data", return_value=char_info
    ) as mock_get:
        asyncio.run(info(ctx, "Thrall", "area-52"))

    mock_get.assert_called_once_with(CommandCharacterData("Thrall", "area-52", "us"))
    ctx.send.assert_awaited_once()
    assert ctx.send.await_args is not None
    assert "embed" in ctx.send.await_args.kwargs


def test_info_command_explicit_region() -> None:
    ctx = MagicMock()
    ctx.send = AsyncMock()
    char_info = CharacterInfoData(
        name="Jaina",
        realm="silvermoon",
        class_=WowClass.MAGE,
        active_spec_name="Frost",
        thumbnail_url="https://example.com/thumb.jpg",
        region=WowRegion.EU,
        faction=WowFaction.ALLIANCE,
        gear={"item_level_equipped": 630},
        guild=None,
        profile_url="https://raider.io/characters/eu/silvermoon/Jaina",
    )

    with patch(
        "doob_bot.main.get_character_info_data", return_value=char_info
    ) as mock_get:
        asyncio.run(info(ctx, "Jaina", "silvermoon", "eu"))

    mock_get.assert_called_once_with(CommandCharacterData("Jaina", "silvermoon", "eu"))
    ctx.send.assert_awaited_once()


def test_ioscore_best_highest_commands_send_embeds() -> None:
    ctx = MagicMock()
    ctx.send = AsyncMock()

    io_data = IoscoreData(
        name="Thrall",
        realm="area-52",
        class_=WowClass.EVOKER,
        active_spec_name="Augmentation",
        thumbnail_url="https://example.com/thumb.jpg",
        mythic_plus_scores=MythicPlusScores(
            all=2500.5, tank=0.0, healer=0.0, dps=2500.5
        ),
    )
    best_data = BestRunData(
        name="Thrall",
        realm="area-52",
        class_=WowClass.EVOKER,
        active_spec_name="Augmentation",
        thumbnail_url="https://example.com/thumb.jpg",
    )
    highest_data = HighestRunData(
        name="Thrall",
        realm="area-52",
        class_=WowClass.EVOKER,
        active_spec_name="Augmentation",
        thumbnail_url="https://example.com/thumb.jpg",
    )

    with patch("doob_bot.main.get_ioscore_data", return_value=io_data):
        asyncio.run(ioscore(ctx, "Thrall", "area-52"))
    with patch("doob_bot.main.get_best_run_data", return_value=best_data):
        asyncio.run(best(ctx, "Thrall", "area-52"))
    with patch("doob_bot.main.get_highest_run_data", return_value=highest_data):
        asyncio.run(highest(ctx, "Thrall", "area-52"))

    assert ctx.send.await_count == 3


def test_info_command_handles_http_error() -> None:
    ctx = MagicMock()
    ctx.send = AsyncMock()

    with patch(
        "doob_bot.main.get_character_info_data",
        side_effect=requests.HTTPError("404 Not Found"),
    ):
        asyncio.run(info(ctx, "Missing", "area-52"))

    ctx.send.assert_awaited_once_with("Oops, something happened")
