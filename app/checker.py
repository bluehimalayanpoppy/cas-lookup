import socket

import time
import httpx


def name (host):
    print(host)
    start = time.perf_counter()

    ip = socket.gethostbyname(host)

    end = time.perf_counter()

    dns_milliseconds = (end - start) * 1000

    print (f"IP: {ip}, DNS: {round(dns_milliseconds,1)} ms")
    
    #syn ack 
    start = time.perf_counter()
    sync = socket.create_connection((ip, 443), timeout=5)
    end = time.perf_counter()

    tcp_milliseconds = (end - start) * 1000
    print (f"TCP: {round(tcp_milliseconds,1)} ms")
    sync.close()

    #http, sending web request to cas site
    start = time.perf_counter()
    r = httpx.get(f"https://{host}")
    end = time.perf_counter()
    status = r.status_code
    http_milliseconds = (end - start) * 1000
    print (f"HTTP: {round(http_milliseconds,1)} ms, status: {status}")
   

name("commonchemistry.cas.org")
name("www.cas.org")


while True: 
    try:
        name("commonchemistry.cas.org")
    except Exception as e:
        print(f"DOWN: {e}")
    try: 
        name("www.cas.org")
    except Exception as e:
        print(f"DOWN: {e}")
    time.sleep(5)