import socket

def run_scan(target):

    ports = [21, 22, 23, 80, 443]
    results = []
    
    for p in ports:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)
        if s.connect_ex((target, p)) == 0:
            results.append(f"[OPEN] Port {p}")
        else:
            results.append(f"[CLOSED] Port {p}")
        s.close()
        
    return results