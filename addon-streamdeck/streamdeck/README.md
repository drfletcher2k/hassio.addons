# Stream Deck Read Profiles

A Home Assistant add-on that reads Elgato Stream Deck profile files and exposes them via a REST API.

## Features

- Lists all Stream Deck profiles (`.sdProfile` archives and plain `.json` files) from a configurable directory
- Parses `.sdProfile` ZIP archives and extracts their `manifest.json`
- Simple REST API for integration with Home Assistant automations or third-party tools

## Installation

1. Add this repository to your Home Assistant add-on store.
2. Install the **Stream Deck Read Profiles** add-on.
3. Configure the `profiles_path` option to point to the directory containing your profile files.
4. Start the add-on.

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/health` | Returns `{"status": "ok"}` |
| GET | `/profiles` | Lists all available profile names |
| GET | `/profiles/<name>` | Returns the parsed content of a profile |

## Configuration

See [DOCS.md](DOCS.md) for full configuration reference.
