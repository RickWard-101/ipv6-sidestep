# IPv6 Sidestep: Rogue RA Lab

This project is a 3-node Docker lab that reproduces a real-world IPv6 local network vulnerability: **Rogue Router Advertisements (RA)**. 

It demonstrates why "we only use IPv4" is not a defense. Modern operating systems have IPv6 enabled by default, and they blindly trust RA messages to configure their default gateway. An attacker on the same Layer 2 segment can forge an RA to intercept traffic (Man-in-the-Middle).

## The Lab Architecture

*   **`router`**: Uses `radvd` to legitimately advertise the network prefix (`fd00::/64`).
*   **`victim`**: Automatically configures its IP and default route via SLAAC based on the router's advertisements.
*   **`attacker`**: Uses Python/Scapy to forge a malicious RA with a "High" router preference, tricking the victim into using the attacker as its gateway.

## How to Run the Lab

**Prerequisites:** Docker and Docker Compose installed.

1. Clone this repository and navigate to the lab folder `cd lab` 

2. Start the containers in the background `docker compose up -d` (Wait ~15 seconds for the containers to download packages and start).

3. Verify the victim's legitimate default route: `docker exec victim ip -6 route` You should see a default route pointing to the real router (fd00::10 or a link-local address).

## Running the Attack

1. Enter the attacker container: `docker exec -it attacker bash` 
    
2. Run the Scapy attack script (located in the /attacks folder): `python3 /rogue_ra.py`

3. Exit the attacker container and check the victim's routing table again: 
``` 
exit
docker exec victim ip -6 route
```

# The Defense (Coming Soon)
