#!/bin/sh
set -eu
image=${1:?pass an image tag}
id=$(docker run --rm -d -p 127.0.0.1::5000 "$image")
trap 'docker stop "$id" >/dev/null 2>&1 || true' EXIT
address=$(docker port "$id" 5000/tcp)
curl -fsS --retry 8 --retry-connrefused --retry-delay 1 --max-time 4 "http://$address/healthz" > /dev/null
curl -fsS --max-time 4 "http://$address/" | grep -F 'Hello from Flask'
