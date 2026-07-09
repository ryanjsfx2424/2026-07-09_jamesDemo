import requests
from scapy.all import *
import numpy as np
import matplotlib.pyplot as plt

scapy_cap = rdpcap('network_sec_monitoring.pcap')

src_ips = []
dst_ips = []
for packet in scapy_cap:
    info = packet.json()

    info = json.loads(info)
    src_ips.append(info['payload']['src'])
    dst_ips.append(info['payload']['dst'])

labels, counts = np.unique(src_ips, return_counts=True)

plt.bar(labels, counts)
plt.savefig("src_ips.png")
plt.close()

inds = counts > 100
bad_ips = labels[inds]
print(bad_ips)

with open(".env", "r") as fid:
    api_key = fid.read()

print("api_key: ", [api_key[-5:]])

for bad_ip in labels:
    url = f'https://www.virustotal.com/api/v3/ip_addresses/{bad_ip}'

    headers = {
        "accept": "application/json",
        "x-apikey": api_key
    }

    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        data = response.json()
        print("data: ", data)
        # Extracting the last analysis stats (malicious, suspicious, clean, etc.)
        stats = data['data']['attributes']['last_analysis_stats']
        print(f"Reputation for {bad_ip}:")
        print(f"Malicious: {stats['malicious']}")
        print(f"Harmless: {stats['harmless']}")
    else:
        print(f"Error: {response.status_code} - {response.text}")
