from scapy.all import *
import datetime

# A dictionary to remember routers we have seen: { MAC_Address: IP_Address }
routers_seen = {}

def analyze_packet(pkt):
    # Check if the packet is an ICMPv6 Router Advertisement (Type 134)
    if ICMPv6ND_RA in pkt:
        src_mac = pkt[Ether].src
        src_ip = pkt[IPv6].src
        
        # If we haven't seen this MAC address before, add it to our list
        if src_mac not in routers_seen:
            routers_seen[src_mac] = src_ip
            time_now = datetime.datetime.now().strftime("%H:%M:%S")
            print(f"[{time_now}] New router detected! MAC: {src_mac} | IP: {src_ip}")
            
            # If we see MORE than one router, that's an attack!
            if len(routers_seen) > 1:
                print("\n" + "🚨"*20)
                print("🚨 [ALERT] ROGUE RA DETECTED! MULTIPLE ROUTERS ON THE NETWORK!")
                print("🚨"*20 + "\n")

print("Starting ND Monitor... Listening for Router Advertisements.")
# Sniff the network forever, looking only at ICMPv6 traffic
sniff(filter="icmp6", prn=analyze_packet, store=False)
