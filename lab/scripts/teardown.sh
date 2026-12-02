#!/bin/bash

cd "$(dirname "$0")/.."

echo "tearing down the laboratory and removing the containers"
docker compose down
echo "All clear!"
