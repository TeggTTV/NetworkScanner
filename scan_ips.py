import os
import subprocess
ips = []
def get_ips():
    func = os.path.join(os.getcwd(), "get_ips.sh")
    x = subprocess.run(["bash", func])
    
    with open('ips.txt', 'r') as f:
        lines = f.readlines()
        lines = [item.strip() for item in lines]
        return lines

get_ips()
