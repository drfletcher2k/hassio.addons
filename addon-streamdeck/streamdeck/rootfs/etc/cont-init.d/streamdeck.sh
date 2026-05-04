#!/usr/bin/with-contenv bashio
# ==============================================================================
# Home Assistant Custom Add-on: Stream Deck Read Profiles
# Configures the add-on before running
# ==============================================================================

declare profiles_path
declare api_port

profiles_path=$(bashio::config 'profiles_path')
api_port=$(bashio::config 'api_port')

bashio::log.info "Profiles path: ${profiles_path}"
bashio::log.info "API port: ${api_port}"

# Ensure profiles directory exists
if ! bashio::fs.directory_exists "${profiles_path}"; then
    mkdir -p "${profiles_path}" \
        || bashio::exit.nok "Failed to create profiles directory: ${profiles_path}"
    bashio::log.info "Created profiles directory: ${profiles_path}"
fi

# Export settings for the Python process
export STREAMDECK_PROFILES_PATH="${profiles_path}"
export STREAMDECK_API_PORT="${api_port}"

# Launch the API server
bashio::log.info "Starting Stream Deck Profiles API..."
exec python3 /opt/streamdeck_profiles.py
