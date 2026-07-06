# CodeAlpha Basic Network Sniffer

## Task 1 – CodeAlpha Cyber Security Internship

This project was developed as part of the **CodeAlpha Cyber Security Internship**.

The Basic Network Sniffer captures live network packets using **Python** and the **Scapy** library. It displays useful information about each packet, including:

- Source IP address
- Destination IP address
- Protocol (TCP, UDP, ICMP)
- Source and destination ports
- Packet length
- Timestamp

The program also logs captured packets to a file and displays protocol statistics when the capture is stopped.

---

## Features

- Capture live network packets
- Display source and destination IP addresses
- Detect TCP, UDP, and ICMP protocols
- Display source and destination ports
- Show packet length
- Timestamp each captured packet
- Save captured packet information to `packets.log`
- Display protocol statistics after stopping the program

---

## Technologies Used

- Python 3
- Scapy
- Npcap (Windows)

---

## Project Structure

```
CodeAlpha_BasicNetworkSniffer/
│── sniffer.py
│── packets.log
│── requirements.txt
│── README.md
│── screenshots/
```

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/CodeAlpha_BasicNetworkSniffer.git
```

2. Install the required package:

```bash
pip install -r requirements.txt
```

3. Install **Npcap** (required for Windows packet capturing).

---

## Usage

Run the program:

```bash
python sniffer.py
```

Then:

1. Open a few websites to generate network traffic.
2. Observe the captured packets in the terminal.
3. Press **Ctrl + C** to stop the program.
4. View the protocol statistics displayed in the terminal.

---

## Screenshots

### Packet Capture

![Packet Capture](screenshots/packet_capture.png)

### Protocol Summary

<img width="1456" height="821" alt="packet-capture" src="https://github.com/user-attachments/assets/007ece6e-28da-4f7b-89aa-a91e7c8eb3b7" />


---

## Learning Outcomes

Through this project, I learned how to:

- Capture live network traffic using Scapy
- Analyze packet headers
- Work with TCP, UDP, and ICMP protocols
- Build a packet sniffer using Python
- Log captured network data
- Understand the importance of Npcap on Windows

---

## Author

Developed by **Yomna** as part of the **CodeAlpha Cyber Security Internship**.
