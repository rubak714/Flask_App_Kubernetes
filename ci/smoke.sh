#!/bin/sh
set -eu
image=${1:?pass an image tag}
id=$(docker run --rm -d -p 127.0.0.1::5000 "$image")
trap 'docker stop "$id" >/dev/null 2>&1 || true' EXIT
address=$(docker port "$id" 5000/tcp)

# The port can be published before Gunicorn starts accepting requests.
attempt=1
until curl -fs --max-time 2 "http://$address/healthz" >/dev/null; do
    if [ "$attempt" -ge 10 ]; then
        echo "Health endpoint unavailable after $attempt attempts" >&2
        docker logs --tail 20 "$id" >&2 || true
        exit 1
    fi
    sleep 1
    attempt=$((attempt + 1))
done
curl -fsS --max-time 4 "http://$address/" | grep -F 'Hello from Flask'
