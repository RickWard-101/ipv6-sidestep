#!/bin/bash

cd "$(dirname "$0")/.."

echo "Starting laboratory IPv6 Sidestep . . . "
docker compose up -d

echo "Wating for container to boot up (May take some seconds) . . ."
sleep 5

clear

echo "========================================================"
echo " laboratory running with success!"
echo "========================================================"
echo "| Container | Papel        | Endereço IPv6            |"
echo "|-----------|--------------|--------------------------|"
echo "| router    | Real Gateway | fd00::10                 |"
echo "| victim    | Target       | fd00::20                 |"
echo "| attacker  | Attacker     | fd00::30                 |"
echo "| monitor   | Defender     | fd00::40                 |"
echo "========================================================"
echo ""
echo "To see attack, open two terminals:"
echo "Terminal 1 (Defence):  docker exec -it monitor python3 /detector/nd_monitor.py"
echo "Terminal 2 (Attack):  docker exec attacker python3 /attacks/rogue_ra.py"
echo ""
