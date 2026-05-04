# Stream Deck Read Profiles - Documentation

## Configuration Options

### `profiles_path` (string, required)

Path inside the container where profile files are stored.

**Default:** `/config/streamdeck/profiles`

Place your `.sdProfile` or `.json` profile files in this directory. The add-on maps the Home Assistant `/config` directory into the container, so the default path corresponds to `<ha-config>/streamdeck/profiles/` on the host.

### `api_port` (int, required)

TCP port the REST API listens on.

**Default:** `8099`

## Profile File Formats

### `.sdProfile` (Elgato Stream Deck export)

Export a profile from the Elgato Stream Deck software and copy the resulting `.sdProfile` file into the profiles directory. The add-on will unzip it and return the `manifest.json` contents.

### `.json`

Place a plain JSON file in the profiles directory. Its contents will be returned as-is.

## API Usage Examples

**List profiles:**
```
GET http://<ha-ip>:8099/profiles
```
```json
{"profiles": ["MyProfile", "Gaming"], "count": 2}
```

**Get a profile:**
```
GET http://<ha-ip>:8099/profiles/MyProfile
```
```json
{"name": "MyProfile", "profile": { ... }}
```

## Support

For issues and feature requests, open an issue at <https://github.com/drfletcher2k/hassio.addons>.
