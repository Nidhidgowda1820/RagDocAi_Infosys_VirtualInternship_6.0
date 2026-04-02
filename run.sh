#!/bin/bash

# Start Reflex services in background with explicit ports
reflex run --env prod --frontend-port 3000 --backend-port 8000 --backend-host 127.0.0.1 &

# Start Caddy in foreground to proxy traffic
caddy run --config Caddyfile
