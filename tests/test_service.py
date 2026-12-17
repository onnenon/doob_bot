from unittest.mock import MagicMock, patch

import pytest
import requests

from doob_bot.models import CommandCharacterData, WowClass
from doob_bot.raider_io.service import (
    API_URL_BASE,
    HEADERS,
    REQUEST_TIMEOUT_SECONDS,
    get_best_run_data,
    get_character_info_data,
    get_character_profile_info,
    get_highest_run_data,
    get_ioscore_data,
)

SAMPLE_RESPONSE = {
    "name": "Scaleborn",
    "realm": "Area 52",
    "class": "Evoker",
    "active_spec_name": "Devastation",
    "thumbnail_url": "https://example.com/thumb.jpg",
    "region": "us",
    "faction": "horde",
    "gear": {"item_level_equipped": 628},
    "guild": {"name": "Dragonflight", "realm": "Area 52"},
    "profile_url": "https://raider.io/characters/us/area-52/Scaleborn",
    "mythic_plus_scores": {"all": 2500.5, "tank": 0.0, "healer": 0.0, "dps": 2500.5},
}


def test_get_character_profile_info_passes_timeout_and_params() -> None:
    mock_response = MagicMock()
    mock_response.json.return_value = SAMPLE_RESPONSE

    with patch(
        "doob_bot.raider_io.service.requests.get", return_value=mock_response
    ) as mock_get:
        result = get_character_profile_info(
            CommandCharacterData("Scaleborn", "area-52", "us"),
            ["gear", "guild"],
        )

    assert result == SAMPLE_RESPONSE
    mock_get.assert_called_once_with(
        f"{API_URL_BASE}characters/profile",
        params={
            "region": "us",
            "realm": "area-52",
            "name": "Scaleborn",
            "fields": "gear,guild",
        },
        headers=HEADERS,
        timeout=REQUEST_TIMEOUT_SECONDS,
    )
    mock_response.raise_for_status.assert_called_once_with()


def test_get_character_profile_info_raises_for_http_error() -> None:
    mock_response = MagicMock()
    mock_response.raise_for_status.side_effect = requests.HTTPError("400 Bad Request")

    with (
        patch("doob_bot.raider_io.service.requests.get", return_value=mock_response),
        pytest.raises(requests.HTTPError),
    ):
        get_character_profile_info(
            CommandCharacterData("Missing", "area-52", "us"),
            None,
        )


def test_service_data_helpers() -> None:
    mock_response = MagicMock()
    mock_response.json.return_value = SAMPLE_RESPONSE
    char_cmd = CommandCharacterData("Scaleborn", "area-52", "us")

    with patch("doob_bot.raider_io.service.requests.get", return_value=mock_response):
        char_info = get_character_info_data(char_cmd)
        ioscore = get_ioscore_data(char_cmd)
        highest = get_highest_run_data(char_cmd)
        best = get_best_run_data(char_cmd)

    assert char_info.class_ is WowClass.EVOKER
    assert ioscore.mythic_plus_scores.all == 2500.5
    assert highest.name == "Scaleborn"
    assert best.name == "Scaleborn"
