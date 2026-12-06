import http.client
import socket
import shutil

def check_connection(host):
    try:
        conn = http.client.HTTPSConnection(host, timeout=5)
        conn.request("GET", "/")
        response = conn.getresponse()
        print(f"HTTP Status: {response.status}")
        conn.close()
    except Exception as error:
        print(f"Connection error: {error}")
        
def get_ip(host):
    try:
        ip = socket.gethostbyname(host)
        print(f"IP Address: {ip}")
    except socket.gaierror:
        print("Unable to resolve hostname")
        
def system_info():
    total, used, free = shutil.disk_usage("/")
    print(f"Total disk: {total // (2**30)} GB")
    print(f"Used disk: {used // (2**30)} GB")
    print(f"Free disk: {free // (2**30)} GB")
    
def main():
    hostname = "example.com"
    print("=== Network Information ===")
    get_ip(hostname)
    print("\n=== HTTP Connection ===")
    check_connection(hostname)
    print("\n=== Disk Information ===")
    system_info()
    print("\n=== Completed ===")

if __name__ == "__main__":
    main()