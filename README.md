***CodeAlpha_BasicNetworkSniffer***


Task 1 of CodeAlpha Cybersecurity Internship

This project was developed as part of the **CodeAlpha Cyber Security Internship**.
The Basic Network Sniffer captures live network packets using Python and the Scapy library. It displays useful information about each packet, including the source and destination IP addresses, protocol type, port numbers, packet length, and timestamp.
----------------------------------------------------------------------------------------------------------------------------------------------------------------------
***Basic Tasks of the file:***
- Capture live network packets.
- Display source and destination IP addresses.
- Detect TCP, UDP, and ICMP protocols.
- Show source and destination ports.
- Display packet length.
- Timestamp each captured packet.
- Save captured packet information to a log file.
- Display protocol statistics when the program exits.
----------------------------------------------------------------------------------------------------------------------------------------------------------------------
***Project Structure:***

CodeAlpha_BasicNetworkSniffer/

│── sniffer.py

│── packets.log

│── requirements.txt

│── README.md

│── screenshots/

----------------------------------------------------------------------------------------------------------------------------------------------------------------------
***Using the Program:***

1. ```bash
python sniffer.py```
2. Run a few websites to capture data.
3. Press **Ctrl + C** to stop the program and display the protocol summary.
