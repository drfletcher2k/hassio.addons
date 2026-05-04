import json
import logging
import os
import sys
import zipfile

from flask import Flask, jsonify, abort

logging.basicConfig(
    stream=sys.stdout,
    format="%(asctime)s %(levelname)s %(message)s",
    level=logging.INFO,
)

app = Flask(__name__)

PROFILES_PATH = os.environ.get("STREAMDECK_PROFILES_PATH", "/config/streamdeck/profiles")
API_PORT = int(os.environ.get("STREAMDECK_API_PORT", "8099"))


def _list_profile_files():
    if not os.path.isdir(PROFILES_PATH):
        return []
    return [
        f for f in os.listdir(PROFILES_PATH)
        if f.endswith(".sdProfile") or f.endswith(".json")
    ]


def _read_sdprofile(path):
    """Read manifest.json from an .sdProfile ZIP archive."""
    with zipfile.ZipFile(path, "r") as zf:
        names = zf.namelist()
        manifest_name = next((n for n in names if n.endswith("manifest.json")), None)
        if manifest_name is None:
            return {"files": names}
        with zf.open(manifest_name) as f:
            return json.load(f)


def _read_json(path):
    with open(path, "r") as f:
        return json.load(f)


@app.route("/profiles", methods=["GET"])
def list_profiles():
    files = _list_profile_files()
    profiles = [os.path.splitext(f)[0] for f in files]
    logging.info("Listing %d profile(s)", len(profiles))
    return jsonify({"profiles": profiles, "count": len(profiles)})


@app.route("/profiles/<name>", methods=["GET"])
def get_profile(name):
    for ext in (".sdProfile", ".json"):
        path = os.path.join(PROFILES_PATH, name + ext)
        if os.path.isfile(path):
            logging.info("Reading profile: %s", path)
            try:
                if ext == ".sdProfile":
                    data = _read_sdprofile(path)
                else:
                    data = _read_json(path)
                return jsonify({"name": name, "profile": data})
            except Exception as exc:
                logging.error("Failed to read profile %s: %s", name, exc)
                abort(500)
    abort(404)


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    if not os.path.isdir(PROFILES_PATH):
        os.makedirs(PROFILES_PATH, exist_ok=True)
        logging.info("Created profiles directory: %s", PROFILES_PATH)
    logging.info("Starting Stream Deck Profiles API on port %d", API_PORT)
    logging.info("Serving profiles from: %s", PROFILES_PATH)
    app.run(host="0.0.0.0", port=API_PORT)
