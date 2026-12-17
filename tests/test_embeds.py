import datetime

from doob_bot.embeds import (
    get_best_run_embed,
    get_char_info_embed,
    get_highest_run_embed,
    get_ioscore_embed,
)
from doob_bot.models import (
    BestRunData,
    CharacterInfoData,
    Guild,
    HighestRunData,
    IoscoreData,
    MythicPlusScores,
    WowClass,
    WowFaction,
    WowRegion,
)


def test_get_char_info_embed_with_guild() -> None:
    char = CharacterInfoData(
        name="Thrall",
        realm="Area 52",
        class_=WowClass.SHAMAN,
        active_spec_name="Enhancement",
        thumbnail_url="https://example.com/thumb.jpg",
        region=WowRegion.US,
        faction=WowFaction.HORDE,
        gear={"item_level_equipped": 625},
        guild=Guild(name="Earthen Ring", realm="Area 52"),
        profile_url="https://raider.io/characters/us/area-52/Thrall",
    )

    embed = get_char_info_embed(char)
    fields = {field.name: field.value for field in embed.fields}

    assert embed.timestamp is not None
    assert embed.timestamp.tzinfo == datetime.UTC
    assert embed.thumbnail.url == "https://example.com/thumb.jpg"
    assert fields["Name"] == "Thrall"
    assert fields["Class"] == "Shaman"
    assert fields["Gear Score"] == "625"
    assert fields["Guild"] == "Earthen Ring"


def test_get_char_info_embed_without_guild_or_ilvl() -> None:
    char = CharacterInfoData(
        name="Lonely",
        realm="Area 52",
        class_=WowClass.EVOKER,
        active_spec_name="Preservation",
        thumbnail_url="https://example.com/thumb.jpg",
        region=WowRegion.EU,
        faction=WowFaction.ALLIANCE,
        gear={},
        guild=None,
        profile_url="https://raider.io/characters/eu/area-52/Lonely",
    )

    embed = get_char_info_embed(char)
    fields = {field.name: field.value for field in embed.fields}

    assert fields["Gear Score"] == "Unknown"
    assert fields["Guild"] == "None"


def test_get_ioscore_embed() -> None:
    data = IoscoreData(
        name="Thrall",
        realm="Area 52",
        class_=WowClass.SHAMAN,
        active_spec_name="Restoration",
        thumbnail_url="https://example.com/thumb.jpg",
        mythic_plus_scores=MythicPlusScores(
            all=3100.5, tank=0.0, healer=3100.5, dps=0.0
        ),
    )

    embed = get_ioscore_embed(data)
    fields = {field.name: field.value for field in embed.fields}

    assert "Mythic plus scores" in fields
    assert "All: 3100.5" in (fields["Mythic plus scores"] or "")
    assert "Healer: 3100.5" in (fields["Mythic plus scores"] or "")


def test_get_best_and_highest_run_embeds() -> None:
    best = BestRunData(
        name="Thrall",
        realm="Area 52",
        class_=WowClass.SHAMAN,
        active_spec_name="Elemental",
        thumbnail_url="https://example.com/thumb.jpg",
    )
    highest = HighestRunData(
        name="Thrall",
        realm="Area 52",
        class_=WowClass.SHAMAN,
        active_spec_name="Elemental",
        thumbnail_url="https://example.com/thumb.jpg",
    )

    best_embed = get_best_run_embed(best)
    highest_embed = get_highest_run_embed(highest)

    assert best_embed.fields[0].value == "Thrall"
    assert highest_embed.fields[0].value == "Thrall"
