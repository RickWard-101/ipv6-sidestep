# IPv6 Sidestep: Rogue RA Lab & Detector

This project is a 4-node Docker lab that reproduces a real-world IPv6 local network vulnerability: **Rogue Router Advertisements (RA)**, and provides a lightweight **Network Intrusion Detection System (NIDS)** to catch the attack.

It demonstrates why "we only use IPv4" is not a defense. Modern operating systems have IPv6 enabled by default, and they blindly trust RA messages to configure their default gateway. An attacker on the same Layer 2 segment can forge an RA to intercept traffic (Man-in-the-Middle).

## The Lab Architecture

The lab simulates a small corporate network using a shared Layer 2 Docker bridge (`fd00::/64`):

*   **`router`**: Uses `radvd` to legitimately advertise the network prefix.
*   **`victim`**: A normal host that automatically configures its IP and default route via SLAAC.
*   **`attacker`**: Uses Python/Scapy to forge a malicious RA with a "High" router preference, tricking the victim into using the attacker as its gateway.
*   **`monitor`**: A Security IDS (Intrusion Detection System) that sniffs the network for anomalies and alerts when multiple routers are detected.

## How to Run the Lab

**Prerequisites:** Docker and Docker Compose installed.

1. Clone this repository and navigate to the lab folder `cd lab` 

2. Start the lab using the automation script:`./lab/scripts/start.sh`

3. Verify the victim's legitimate default route: `docker exec victim ip -6 route` You should see a default route pointing to the real router (fd00::10 or a link-local address).

## Running the Attack & Defense

To see the attack in action, you will need two terminal windows.

__Terminal 1 (The Defense)__ 
start the network monitor: `docker exec -it monitor python3 /detector/nd_monitor.py`

The monitor will start listening for Router Advertisements.

__Terminal 2 (The Attack)__
Launch the rogue RA script from the attacker container:
1. Enter the attacker container: `docker exec -it attacker bash` 
    
2. Run the Scapy attack script (located in the /attacks folder): `python3 /rogue_ra.py`

3. Exit the attacker container and check the victim's routing table again: 
``` 
exit
docker exec victim ip -6 route
```

__Closing Docker and Laboratory__

Close the lab using the automation script:`./lab/scripts/start.sh`




###Concepts Covered

    IPv6 SLAAC (Stateless Address Autoconfiguration)

    ICMPv6 Router Advertisements (RA) and Link-Local addresses

    Layer 2 vs Layer 3 adjacency

    Packet crafting with Scapy

    Network Intrusion Detection (NIDS)
