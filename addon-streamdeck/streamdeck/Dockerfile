ARG BUILD_FROM=homeassistant/amd64-base:3.14
# hadolint ignore=DL3006
FROM ${BUILD_FROM}

WORKDIR /opt

SHELL ["/bin/bash", "-o", "pipefail", "-c"]

RUN apk add --no-cache \
        python3 \
        py3-pip \
    && pip3 install --no-cache-dir \
        flask

COPY rootfs /

ARG BUILD_ARCH
ARG BUILD_DATE
ARG BUILD_REF
ARG BUILD_VERSION

LABEL \
    io.hass.name="Stream Deck Read Profiles" \
    io.hass.description="Reads Elgato Stream Deck profiles and exposes them via a REST API" \
    io.hass.arch="${BUILD_ARCH}" \
    io.hass.type="addon" \
    io.hass.version=${BUILD_VERSION} \
    maintainer="drfletcher2k" \
    org.opencontainers.image.title="Stream Deck Read Profiles" \
    org.opencontainers.image.description="Reads Elgato Stream Deck profiles and exposes them via a REST API" \
    org.opencontainers.image.vendor="drfletcher2k Add-ons" \
    org.opencontainers.image.authors="drfletcher2k" \
    org.opencontainers.image.licenses="MIT" \
    org.opencontainers.image.url="https://github.com/drfletcher2k/hassio.addons" \
    org.opencontainers.image.source="https://github.com/drfletcher2k/hassio.addons/addon-streamdeck" \
    org.opencontainers.image.documentation="https://raw.githubusercontent.com/drfletcher2k/hassio.addons/master/addon-streamdeck/streamdeck/DOCS.md" \
    org.opencontainers.image.created=${BUILD_DATE} \
    org.opencontainers.image.revision=${BUILD_REF} \
    org.opencontainers.image.version=${BUILD_VERSION}
