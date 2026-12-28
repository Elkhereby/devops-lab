#!/bin/bash

url="${1:-http://127.0.0.1:8000/health}"

if curl -f -s -S --max-time 5 "$url" > /dev/null; then
	echo "App health check passed"
	exit 0
else
	echo "App health check failed"
	exit 1
fi
