from collections.abc import Mapping
from dataclasses import dataclass
from enum import StrEnum
from typing import Any, Self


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


@dataclass(frozen=True)
class Guild:
    name: str
    realm: str

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> Self:
        return cls(
            name=str(data["name"]),
            realm=str(data["realm"]),
        )


@dataclass(frozen=True)
class CommandCharacterData:
    char_name: str
    realm: str
    region: str = "us"


@dataclass(frozen=True)
class MythicPlusScores:
    all: float
    tank: float
    healer: float
    dps: float

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> Self:
        return cls(
            all=float(data["all"]),
            tank=float(data["tank"]),
            healer=float(data["healer"]),
            dps=float(data["dps"]),
        )


@dataclass(frozen=True)
class CharacterBaseData:
    name: str
    realm: str
    class_: WowClass
    active_spec_name: str
    thumbnail_url: str

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> Self:
        return cls(
            name=str(data["name"]),
            realm=str(data["realm"]),
            class_=WowClass(data["class"]),
            active_spec_name=str(data["active_spec_name"]),
            thumbnail_url=str(data["thumbnail_url"]),
        )


@dataclass(frozen=True)
class CharacterInfoData(CharacterBaseData):
    region: WowRegion
    faction: WowFaction
    gear: dict[str, Any]
    guild: Guild | None
    profile_url: str

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> Self:
        raw_guild = data.get("guild")
        guild = (
            Guild.from_dict(raw_guild)
            if isinstance(raw_guild, Mapping)
            and "name" in raw_guild
            and "realm" in raw_guild
            else None
        )
        raw_gear = data.get("gear")
        gear = dict(raw_gear) if isinstance(raw_gear, Mapping) else {}
        return cls(
            name=str(data["name"]),
            realm=str(data["realm"]),
            class_=WowClass(data["class"]),
            active_spec_name=str(data["active_spec_name"]),
            thumbnail_url=str(data["thumbnail_url"]),
            region=WowRegion(data["region"]),
            faction=WowFaction(data["faction"]),
            gear=gear,
            guild=guild,
            profile_url=str(data["profile_url"]),
        )


@dataclass(frozen=True)
class IoscoreData(CharacterBaseData):
    mythic_plus_scores: MythicPlusScores

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> Self:
        raw_scores = data["mythic_plus_scores"]
        if not isinstance(raw_scores, Mapping):
            raise TypeError("Expected 'mythic_plus_scores' to be a mapping")
        return cls(
            name=str(data["name"]),
            realm=str(data["realm"]),
            class_=WowClass(data["class"]),
            active_spec_name=str(data["active_spec_name"]),
            thumbnail_url=str(data["thumbnail_url"]),
            mythic_plus_scores=MythicPlusScores.from_dict(raw_scores),
        )


@dataclass(frozen=True)
class HighestRunData(CharacterBaseData):
    pass


@dataclass(frozen=True)
class BestRunData(CharacterBaseData):
    pass
