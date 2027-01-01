# 0.18: new Home Assistant builder – multi-arch base image, no build.yaml any more
# https://developers.home-assistant.io/blog/2026/04/02/builder-migration
ARG BUILD_FROM=ghcr.io/home-assistant/base-python:3.13-alpine3.22
FROM ${BUILD_FROM}

# tzdata: local dates for trips; no compilers needed (binary wheels only)
RUN apk add --no-cache tzdata

COPY requirements.txt /tmp/requirements.txt
RUN pip3 install --no-cache-dir --only-binary=:all: -r /tmp/requirements.txt \
    && rm /tmp/requirements.txt

COPY app /app
COPY run.sh /run.sh
RUN chmod a+x /run.sh

WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 WORLDMAP_DATA=/data
CMD [ "/run.sh" ]

# 0.18: the web server must answer; the Supervisor watchdog restarts an unhealthy app
HEALTHCHECK --interval=60s --timeout=10s --start-period=120s --retries=3 \
    CMD python3 -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8099/health', timeout=8)" || exit 1

LABEL \
    org.opencontainers.image.title="Worldmap" \
    org.opencontainers.image.description="Your trips on a map – from Home Assistant, OwnTracks and Google exports, with smart questions. Works offline." \
    org.opencontainers.image.source="https://github.com/magi1982/ha-worldmap" \
    org.opencontainers.image.licenses="MIT"
