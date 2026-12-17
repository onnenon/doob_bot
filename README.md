# Doob Bot

[![Checks](https://github.com/onnenon/doob_bot/actions/workflows/main.yml/badge.svg)](https://github.com/onnenon/doob_bot/actions/workflows/main.yml)

A simple Raider.io bot for Discord.

## Add the bot to a Discord server

1. Open the Discord authorization [link](https://discord.com/oauth2/authorize?client_id=447202191909060613&scope=bot).
2. Choose the Discord server where you would like to add the bot.
3. Type a command in a text channel.

## Bot Commands

**Replace any spaces in realm names with an underscore** _(e.g., `shattered hand` becomes `shattered_hand`)_.

All commands require a character name and realm name. If no region is given, the bot defaults to `us`.

| Command                                      | Description                                            |
| -------------------------------------------- | ------------------------------------------------------ |
| `#info <character> <realm_name> [region]`    | Basic info about a character.                          |
| `#ioscore <character> <realm_name> [region]` | The Raider.io score of a character.                    |
| `#highest <character> <realm_name> [region]` | Highest mythic dungeons completed by a character.      |
| `#best <character> <realm_name> [region]`    | Best scoring mythic dungeons completed by a character. |

## Screenshots

### `#ioscore` command

![ioscore screenshot](media/ioscore_screen.png)

### `#info` command

![info command](media/info_screen.png)

## Self-Hosting & Development

### Prerequisites

- Python 3.14+
- [`uv`](https://docs.astral.sh/uv/)
- [`just`](https://github.com/casey/just) (optional task runner)
- A Discord bot application with the **Message Content Intent** enabled in the [Discord Developer Portal](https://discord.com/developers/applications) (required for `#` prefix commands).

### Setup & Run

```sh
git clone https://github.com/onnenon/doob_bot.git
cd doob_bot
just sync
cp .env.example .env
# Edit .env and set BOT_TOKEN to your Discord bot token
just run
```

You can also run the bot directly without `just`:

```sh
uv sync --locked --dev
uv run --env-file .env doob-bot
```

Add your bot to a server using your application's client ID:

`https://discord.com/oauth2/authorize?client_id=<your_client_id>&scope=bot`

### Checks & Tests

```sh
just check      # Run ruff lint, ruff format --check, ty typecheck, and pytest
just test       # Run pytest with coverage report
just lint       # Run ruff check .
just format     # Format code with ruff format .
just typecheck  # Run ty check
just build      # Build sdist and wheel with uv build
```
