import socket
import requests
import whois
import nmap
from bs4 import BeautifulSoup

def get_ip(domain):
    try:
        ip = socket.gethostbyname(domain)
        print(f"[+] IP Address: {ip}")
    except socket.geierror :
        print(f"[-] Could not resolve Domain.")

def scan_ports(ip):
    scanner = nmap.PortScanner()
    scanner.scan(ip, '1-1024')
    for proto in scanner[ip].all_protocols():
        ports = scanner[ip][proto].keys()
        for port in ports:
            print(f"[+] Open Port: {port}/{proto}")

def get_whois(domain):
    try:
        info = whois.whois(domain)
        print(f"[+] Whois Info: {info}")
    except Exception as e:
        print("[-] Whois lookup failed.")

def scan_website(url):
    try:
        response = requests.get(url)
        soup = BeautifulSoup(response.text, 'html.parser')
        print("[+] Title:", soup.title.string)
        print("[+] Meta Tags:")
        for tag in soup.find_all('meta'):
            print(tag)
    except Exception as e:
        print("[-] Website scanning failed.")

def main():
    domain = input("Enter target domain: ")
    get_ip(domain)
    get_whois(domain)
    scan_ports(domain)
    scan_website(f"http://{domain}")

