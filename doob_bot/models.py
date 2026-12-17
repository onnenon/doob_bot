from collections.abc import Mapping
from dataclasses import dataclass
from enum import StrEnum
from typing import Any

from pydantic import BaseModel, ConfigDict, Field, field_validator


class WowClass(StrEnum):
    DH = "Demon Hunter"
    DK = "Death Knight"
    DRUID = "Druid"
    EVOKER = "Evoker"
    HUNTER = "Hunter"
    MONK = "Monk"
    MAGE = "Mage"
    PALADIN = "Paladin"
    PRIEST = "Priest"
    ROGUE = "Rogue"
    SHAMAN = "Shaman"
    WARRIOR = "Warrior"
    WARLOCK = "Warlock"


class WowRegion(StrEnum):
    US = "us"
    EU = "eu"
    KR = "kr"
    TW = "tw"


class WowFaction(StrEnum):
    ALLIANCE = "alliance"
    HORDE = "horde"


class Guild(BaseModel):
    model_config = ConfigDict(extra="ignore")

    name: str
    realm: str


@dataclass(frozen=True)
class CommandCharacterData:
    char_name: str
    realm: str
    region: str = "us"


class MythicPlusScores(BaseModel):
    model_config = ConfigDict(extra="ignore")

    all: float
    tank: float
    healer: float
    dps: float


class CharacterBaseData(BaseModel):
    model_config = ConfigDict(extra="ignore", populate_by_name=True)

    name: str
    realm: str
    class_: WowClass = Field(alias="class")
    active_spec_name: str
    thumbnail_url: str


class CharacterInfoData(CharacterBaseData):
    region: WowRegion
    faction: WowFaction
    gear: dict[str, Any] = Field(default_factory=dict)
    guild: Guild | None = None
    profile_url: str

    @field_validator("guild", mode="before")
    @classmethod
    def _empty_guild_to_none(cls, value: Any) -> Any:
        if isinstance(value, Mapping) and not value:
            return None
        return value


class IoscoreData(CharacterBaseData):
    mythic_plus_scores: MythicPlusScores


class HighestRunData(CharacterBaseData):
    pass


class BestRunData(CharacterBaseData):
    pass
