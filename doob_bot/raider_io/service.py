import logging
from typing import Any

import requests

from doob_bot.models import (
    BestRunData,
    CharacterInfoData,
    CommandCharacterData,
    HighestRunData,
    IoscoreData,
)

LOGGER = logging.getLogger(__name__)
API_URL_BASE = "https://raider.io/api/v1/"
HEADERS = {"Content-Type": "application/json"}
REQUEST_TIMEOUT_SECONDS = 10


def get_character_profile_info(
    char_data: CommandCharacterData,
    fields: list[str] | None,
) -> dict[str, Any]:
    url = f"{API_URL_BASE}characters/profile"
    params: dict[str, str] = {
        "region": char_data.region,
        "realm": char_data.realm,
        "name": char_data.char_name,
    }
    if fields:
        params["fields"] = ",".join(fields)

    LOGGER.debug("Requesting %s with params=%s", url, params)

    response = requests.get(
        url,
        params=params,
        headers=HEADERS,
        timeout=REQUEST_TIMEOUT_SECONDS,
    )
    response.raise_for_status()
    response_json: dict[str, Any] = response.json()
    LOGGER.debug(response_json)
    return response_json


def get_character_info_data(char_data: CommandCharacterData) -> CharacterInfoData:
    response_json = get_character_profile_info(char_data, ["gear", "guild"])
    return CharacterInfoData.model_validate(response_json)


def get_ioscore_data(char_data: CommandCharacterData) -> IoscoreData:
    response_json = get_character_profile_info(char_data, ["mythic_plus_scores"])
    return IoscoreData.model_validate(response_json)


def get_highest_run_data(char_data: CommandCharacterData) -> HighestRunData:
    response_json = get_character_profile_info(
        char_data, ["mythic_plus_highest_level_runs"]
    )
    return HighestRunData.model_validate(response_json)


def get_best_run_data(char_data: CommandCharacterData) -> BestRunData:
    response_json = get_character_profile_info(char_data, ["mythic_plus_best_runs"])
    return BestRunData.model_validate(response_json)
