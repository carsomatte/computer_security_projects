from scapy.all import *
import sys

# Complete this function!
def process_pcap(pcap_fname):
    #sent_dict format: (IP address that sent SYN packet, amount of times that IP address sent a SYN packet)
    #recieve_dict format: (IP address that recieved SYN+ACK packet, amount of times that IP address recieved a SYN+ACK packet)
    sent_dict = {}
    receive_dict = {}

    for pkt in PcapReader(pcap_fname):
        # Check for Ether, IP, and TCP header
        if not (pkt.haslayer(Ether) and pkt.haslayer(IP) and pkt.haslayer(TCP)):
            continue

        src = pkt[IP].src
        dst = pkt[IP].dst

        tcp_layer=pkt[TCP]
        flags = tcp_layer.flags
        flags_str = tcp_layer.sprintf('%TCP.flags%')

        if flags_str == 'S':
            if src in sent_dict:
                sent_dict[src]+=1
            else:
                sent_dict[src] = 1
        if flags_str == 'SA':
            if dst in receive_dict:
                receive_dict[dst]+=1
            else:
                receive_dict[dst] = 1

        '''
        if 'S' in flags_str or 'SA' in flags_str:
            print(f"{src} -> {dst} Flags: {flags_str}")
        '''
    #print(f"sent_dict: {sent_dict}")
    #print(f"recieve_dict: {recieve_dict}")

    for ip in sent_dict:
        syn_sent = sent_dict[ip] #amount of SYN packets sent 
        synack_received = receive_dict.get(ip,0) #amout of SYN+ACK packets received
        if syn_sent > 3*synack_received:
            print(ip)

if __name__=='__main__':
    if len(sys.argv) != 2:
        print('Use: python3 detector.py file.pcap')
        sys.exit(-1)
    process_pcap(sys.argv[1])
