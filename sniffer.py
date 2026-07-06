from scapy.all import sniff, IP, TCP, UDP, ICMP
from datetime import datetime
packet_count = 0
stats = {"TCP": 0, "UDP": 0, "ICMP": 0, "Other": 0}
log_file = open("packets.log", "a")
def packet_callback(packet):
    global packet_count
    packet_count += 1
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    if packet.haslayer(IP):
        src = packet[IP].src
        dst = packet[IP].dst
        protocol = "Other"
        if packet.haslayer(TCP):
            protocol = "TCP"
            sport = packet[TCP].sport
            dport = packet[TCP].dport
        elif packet.haslayer(UDP):
            protocol = "UDP"
            sport = packet[UDP].sport
            dport = packet[UDP].dport
        elif packet.haslayer(ICMP):
            protocol = "ICMP"
            sport = "-"
            dport = "-"
        else:
            sport = "-"
            dport = "-"
        stats[protocol] += 1
        output = (
            f"\n{'='*70}\n"
            f"Packet #{packet_count}\n"
            f"Time: {timestamp}\n"
            f"Source IP: {src}\n"
            f"Destination IP: {dst}\n"
            f"Protocol: {protocol}\n"
            f"Source Port: {sport}\n"
            f"Destination Port: {dport}\n"
            f"Packet Length: {len(packet)} bytes\n"
        )
        print(output)
        log_file.write(output)
        log_file.flush()
def main():
    print("=" * 70)
    print("      CodeAlpha - Basic Network Sniffer")
    print("=" * 70)
    print("Capturing packets...")
    print("Press Ctrl+C to stop.\n")

    try:
        sniff(prn=packet_callback, store=False)
    except KeyboardInterrupt:
        pass
    finally:
        print("\n\nCapture Stopped.\n")
        print(f"Total Packets: {packet_count}")

        print("\nProtocol Statistics")
        print("-------------------")

        for proto, count in stats.items():
            print(f"{proto}: {count}")

        log_file.close()
if __name__ == "__main__":
    main()