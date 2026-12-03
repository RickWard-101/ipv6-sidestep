# IPv6 Sidestep: Rogue RA Lab & Detector

This project is a 4-node Docker lab that reproduces real-world IPv6 local network vulnerabilities: **Rogue Router Advertisements (RA)** and **Duplicate Address Detection (DAD) DoS**. It also provides a lightweight **Network Intrusion Detection System (NIDS)** to catch the attacks.

It demonstrates why "we only use IPv4" is not a defense. Modern operating systems have IPv6 enabled by default, and they blindly trust RA messages to configure their default gateway. An attacker on the same Layer 2 segment can forge an RA to intercept traffic (Man-in-the-Middle).

## The Lab Architecture

The lab simulates a small corporate network using a shared Layer 2 Docker bridge (`fd00::/64`):

*   **`router`**: Uses `radvd` to legitimately advertise the network prefix (`fd00::10`).
*   **`victim`**: A normal host that automatically configures its IP and default route via SLAAC (`fd00::20`).
*   **`attacker`**: Uses Python/Scapy to forge malicious packets (`fd00::30`).
*   **`monitor`**: A Security IDS that sniffs the network for anomalies and alerts when multiple routers are detected (`fd00::40`).

## How to Run the Lab

**Prerequisites:** Docker and Docker Compose installed.

1. Clone this repository: `git clone https://github.com/RickWard-101/ipv6-sidestep.git` and after that `cd ipv6-sidestep` .

2. Start the lab using the automation script:`./lab/scripts/start.sh` (This script will start the containers and print a table with all the IPv6 addresses).

3. Verify the victim's legitimate default route: `docker exec victim ip -6 route` You should see a default route pointing to the real router.


## Attack 1: Rogue Router Advertisement (MitM)

This attack tricks the victim into using the attacker as its default gateway. You will need two terminal windows.

__Terminal 1 (The Defense)__
Start the network monitor to watch for anomalies:
`docker exec -it monitor python3 /detector/nd_monitor.py`

__Terminal 2 (The Attack)__
Launch the rogue RA script from the attacker container:
`docker exec attacker python3 /attacks/rogue_ra.py`

The Result:
Go back to Terminal 1. The monitor will flash a red [ALERT] ROGUE RA DETECTED! warning. Check the victim's routing table `docker exec victim ip -6 route`. It is now routing traffic through the attacker's link-local address.

When Linux received the attacker's fake RA, it didn't delete the real router. Instead, it thought: 
"Cool, now I have two routers with the same priority. I'll perform load balancing (ECMP – Equal-Cost Multi-Path) and split my traffic between the two."

If you get the victim to ping the internet at this point, half of the packets will go to the real router, while the other half will land right in the attacker's lap.
Since the attacker isn't forwarding the packets (they are merely listening), half of the ping requests will fail. But the damage is done. The attacker now has access to the victim's traffic.

## Attack 2: DAD DoS (Denial of Service)

This attack prevents new devices from joining the network by flooding fake Neighbor Advertisements. Keep two terminal windows open.

__Terminal 1 (The Attack)__
Start the DAD DoS script:
`docker exec -it attacker python3 /attacks/dad_dos.py`

__Terminal 2 (The Victim)__
Force the victim to try and claim a new IP address (fd00::99):
`docker exec victim ip -6 addr add fd00::99/64 dev eth0`

The Result:

Terminal 1 will print that it intercepted the DAD request and defended the IP.
Terminal 2 will hang for a moment. If you check the victim's IPs `docker exec victim ip -6 addr`, fd00::99 will be missing because the victim gave up.

To see the attack work properly, you need to make the victim try to claim a brand new IP that it has never seen before.
Go to your victim terminal and try a completely random new IP, like .200:
`docker exec victim ip -6 addr add fd00::200/64 dev eth0` You will the the attacker will have a prompt saying `[!] Intercepted DAD request for fd00::200`

## Closing the Lab

When you are done experimenting, tear down the containers and clean up the network using the teardown script: `./lab/scripts/teardown.sh`

# Concepts Covered
-> IPv6 SLAAC (Stateless Address Autoconfiguration)

-> ICMPv6 Router Advertisements (RA) and Link-Local addresses

-> Neighbor Discovery (ND) and Duplicate Address Detection (DAD)

-> Layer 2 vs Layer 3 adjacency

-> Packet crafting with Scapy

-> Network Intrusion Detection (NIDS)


# Disclaimer
This project is for educational purposes only. Do not use these techniques on networks you do not own or have permission to test.
