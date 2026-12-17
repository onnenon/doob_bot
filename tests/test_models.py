import pytest
from pydantic import ValidationError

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

BASE_CHARACTER_PAYLOAD = {
    "name": "Scaleborn",
    "race": "Dracthyr",
    "class": "Evoker",
    "active_spec_name": "Devastation",
    "active_spec_role": "DPS",
    "gender": "female",
    "faction": "horde",
    "achievement_points": 15200,
    "honorable_kills": 0,
    "thumbnail_url": "https://render.worldofwarcraft.com/us/character/area-52/1/avatar.jpg",
    "region": "us",
    "realm": "Area 52",
    "profile_url": "https://raider.io/characters/us/area-52/Scaleborn",
    "gear": {
        "item_level_equipped": 628,
        "item_level_total": 631,
    },
    "guild": {
        "name": "Dragonflight",
        "realm": "Area 52",
    },
}


def test_character_info_model_validate_evoker_with_guild() -> None:
    char = CharacterInfoData.model_validate(BASE_CHARACTER_PAYLOAD)

    assert char.name == "Scaleborn"
    assert char.realm == "Area 52"
    assert char.class_ is WowClass.EVOKER
    assert char.active_spec_name == "Devastation"
    assert char.region is WowRegion.US
    assert char.faction is WowFaction.HORDE
    assert char.gear["item_level_equipped"] == 628
    assert char.guild == Guild(name="Dragonflight", realm="Area 52")
    assert char.profile_url == "https://raider.io/characters/us/area-52/Scaleborn"


@pytest.mark.parametrize("guild_value", [None, {}])
def test_character_info_model_validate_guildless(guild_value: object) -> None:
    payload = {**BASE_CHARACTER_PAYLOAD, "guild": guild_value}
    char = CharacterInfoData.model_validate(payload)
    assert char.guild is None


def test_character_info_model_validate_missing_guild_key() -> None:
    payload = {k: v for k, v in BASE_CHARACTER_PAYLOAD.items() if k != "guild"}
    char = CharacterInfoData.model_validate(payload)
    assert char.guild is None


def test_ioscore_model_validate_numeric_scores() -> None:
    payload = {
        **BASE_CHARACTER_PAYLOAD,
        "mythic_plus_scores": {
            "all": 2845.6,
            "dps": 2845.6,
            "healer": 1200,
            "tank": 0,
            "spec_0": 2845.6,
        },
    }

    data = IoscoreData.model_validate(payload)
    assert data.class_ is WowClass.EVOKER
    assert data.mythic_plus_scores == MythicPlusScores(
        all=2845.6,
        tank=0.0,
        healer=1200.0,
        dps=2845.6,
    )


def test_ioscore_model_validate_invalid_scores_type() -> None:
    payload = {**BASE_CHARACTER_PAYLOAD, "mythic_plus_scores": "invalid"}
    with pytest.raises(ValidationError):
        IoscoreData.model_validate(payload)


def test_best_and_highest_run_model_validate() -> None:
    best = BestRunData.model_validate(BASE_CHARACTER_PAYLOAD)
    highest = HighestRunData.model_validate(BASE_CHARACTER_PAYLOAD)

    assert best.name == "Scaleborn"
    assert best.class_ is WowClass.EVOKER
    assert highest.name == "Scaleborn"
    assert highest.class_ is WowClass.EVOKER


def test_invalid_class_raises_validation_error() -> None:
    payload = {**BASE_CHARACTER_PAYLOAD, "class": "Bard"}
    with pytest.raises(ValidationError):
        CharacterInfoData.model_validate(payload)
