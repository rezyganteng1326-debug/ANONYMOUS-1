import os
import sys
import requests
import phonenumbers
from phonenumbers import geocoder, carrier, timezone
import socket
import time
import hashlib
import random
import string
import json
import subprocess
from urllib.parse import urlparse

# WARNA
a = "\033[1;30m"
m = "\033[1;31m"
h = "\033[1;32m"
k = "\033[1;33m"
c = "\033[1;36m"
p = "\033[1;37m"
r = "\033[0m"

def clear():
    os.system("clear")

def header():
    clear()
    print(f"""{m}
╔══════════════════════════════════════════════════════════════╗
║                    ANONYMOUS TOOLS                        ║
╠══════════════════════════════════════════════════════════════╣
║ {h} Author {m}:{k} OXY                                           {m}║
║ {h} Version{m}:{k} 5.0.0                                       {m}║
║ {h} Tools {m} :{k} 16 FITUR                                    {m}║
╚══════════════════════════════════════════════════════════════╝
""")

def menu():
    header()
    print(f"""
    {h}[{m}1{h}]{k} 📱 Phone Number Info
    {h}[{m}2{h}]{k} 📍 IP Address Info
    {h}[{m}3{h}]{k} 🔍 Username OSINT
    {h}[{m}4{h}]{k} 🌐 My IP
    {h}[{m}5{h}]{k} 🔗 URL Shortener
    {h}[{m}6{h}]{k} 🔐 Hash Generator
    {h}[{m}7{h}]{k} 🔑 Password Generator
    {h}[{m}8{h}]{k} 📱 Phone Generator
    {h}[{m}9{h}]{k} 📧 Email Generator
    {h}[{m}10{h}]{k} 📄 HTTP Status Checker
    {h}[{m}11{h}]{k} 🔍 Website Info
    {h}[{m}12{h}]{k} 🔍 Port Scanner
    {h}[{m}13{h}]{k} 🔍 DNS Lookup
    {h}[{m}14{h}]{k} 📄 Whois Lookup
    {h}[{m}15{h}]{k} 📱 QR Code Generator
    {h}[{m}16{h}]{k} 💀 SPAM REPORT WA
    {h}[{m}0{h}]{k} Exit
""")

# 🔥 1. PHONE INFO
def phone_info():
    clear()
    print(f"{h}📱 PHONE NUMBER INFO{r}")
    nomor = input(f"{k}📌 Masukkan nomor (628xxx): {r}")
    try:
        p = phonenumbers.parse(nomor)
        valid = phonenumbers.is_valid_number(p)
        wilayah = geocoder.description_for_number(p, "id")
        operator = carrier.name_for_number(p, "id")
        zona = timezone.time_zones_for_number(p)
        intl = phonenumbers.format_number(p, phonenumbers.PhoneNumberFormat.INTERNATIONAL)
        lokal = phonenumbers.format_number(p, phonenumbers.PhoneNumberFormat.NATIONAL)
        
        print(f"""
    {h}╔════════════════════════════════════════════╗
    ║            HASIL PHONE INFO                 ║
    ╠════════════════════════════════════════════╣
    ║ {k}International {h}: {intl}
    ║ {k}Local          {h}: {lokal}
    ║ {k}Status         {h}: {"✅ VALID" if valid else "❌ INVALID"}
    ║ {k}Region         {h}: {wilayah if wilayah else "-"}
    ║ {k}Operator       {h}: {operator if operator else "-"}
    ║ {k}Timezone       {h}: {", ".join(zona) if zona else "-"}
    ╚════════════════════════════════════════════╝
        """)
    except Exception as e:
        print(f"{m}❌ Error: {e}{r}")

# 🔥 2. IP INFO
def ip_info():
    clear()
    print(f"{h}📍 IP ADDRESS INFO{r}")
    ip = input(f"{k}📌 Masukkan IP: {r}")
    try:
        r = requests.get(f"http://ip-api.com/json/{ip}")
        d = r.json()
        if d.get("status") == "fail":
            print(f"{m}❌ {d.get('message', 'IP tidak valid')}{r}")
            return
        print(f"""
    {h}╔════════════════════════════════════════════╗
    ║            HASIL IP INFO                    ║
    ╠════════════════════════════════════════════╣
    ║ {k}IP          {h}: {d.get('query', '-')}
    ║ {k}Country     {h}: {d.get('country', '-')} ({d.get('countryCode', '-')})
    ║ {k}Region      {h}: {d.get('regionName', '-')}
    ║ {k}City        {h}: {d.get('city', '-')}
    ║ {k}ISP         {h}: {d.get('isp', '-')}
    ║ {k}Lat/Lon     {h}: {d.get('lat', '-')} / {d.get('lon', '-')}
    ║ {k}Timezone    {h}: {d.get('timezone', '-')}
    ║ {k}Proxy       {h}: {"✅ Ya" if d.get('proxy') else "❌ Tidak"}
    ╚════════════════════════════════════════════╝
        """)
    except Exception as e:
        print(f"{m}❌ Error: {e}{r}")

# 🔥 3. USERNAME OSINT
def username_osint():
    clear()
    print(f"{h}🔍 USERNAME OSINT{r}")
    username = input(f"{k}📌 Masukkan username: {r}")
    situs = {
        "GitHub": f"https://github.com/{username}",
        "Instagram": f"https://instagram.com/{username}",
        "Twitter": f"https://twitter.com/{username}",
        "TikTok": f"https://tiktok.com/@{username}",
        "YouTube": f"https://youtube.com/@{username}",
        "Reddit": f"https://reddit.com/user/{username}",
        "Telegram": f"https://t.me/{username}",
        "Facebook": f"https://facebook.com/{username}",
        "Steam": f"https://steamcommunity.com/id/{username}",
        "GitLab": f"https://gitlab.com/{username}",
        "Pinterest": f"https://pinterest.com/{username}",
        "Twitch": f"https://twitch.tv/{username}",
        "LinkedIn": f"https://linkedin.com/in/{username}",
        "Tumblr": f"https://tumblr.com/{username}",
    }
    print(f"\n{k}🔍 Mencari di {len(situs)} situs...{r}")
    found = 0
    for nama, url in situs.items():
        try:
            req = requests.get(url, timeout=5)
            if req.status_code == 200:
                print(f"    {h}✅ {nama:<10} : {url}{r}")
                found += 1
            else:
                print(f"    {a}❌ {nama:<10} : Not Found{r}")
        except:
            print(f"    {a}⚠️ {nama:<10} : Timeout{r}")
    print(f"\n{h}✅ Found: {found} / {len(situs)}{r}")

# 🔥 4. MY IP
def my_ip():
    clear()
    print(f"{h}📍 MY IP ADDRESS{r}")
    try:
        r = requests.get("https://api.ipify.org?format=json")
        ip = r.json().get('ip', '-')
        print(f"""
    {h}╔════════════════════════════════════════════╗
    ║            MY IP ADDRESS                    ║
    ╠════════════════════════════════════════════╣
    ║ {k}IP {h}: {ip}
    ╚════════════════════════════════════════════╝
        """)
    except Exception as e:
        print(f"{m}❌ Error: {e}{r}")

# 🔥 5. URL SHORTENER
def url_shortener():
    clear()
    print(f"{h}🔗 URL SHORTENER{r}")
    url = input(f"{k}📌 Masukkan URL: {r}")
    try:
        r = requests.get(f"https://tinyurl.com/api-create.php?url={url}")
        print(f"""
    {h}╔════════════════════════════════════════════╗
    ║            SHORT URL                        ║
    ╠════════════════════════════════════════════╣
    ║ {k}Original {h}: {url}
    ║ {k}Short    {h}: {r.text}
    ╚════════════════════════════════════════════╝
        """)
    except Exception as e:
        print(f"{m}❌ Error: {e}{r}")

# 🔥 6. HASH GENERATOR
def hash_gen():
    clear()
    print(f"{h}🔐 HASH GENERATOR{r}")
    text = input(f"{k}📌 Masukkan teks: {r}")
    print(f"""
    {h}╔════════════════════════════════════════════╗
    ║            HASH RESULT                      ║
    ╠════════════════════════════════════════════╣
    ║ {k}MD5    {h}: {hashlib.md5(text.encode()).hexdigest()}
    ║ {k}SHA1   {h}: {hashlib.sha1(text.encode()).hexdigest()}
    ║ {k}SHA256 {h}: {hashlib.sha256(text.encode()).hexdigest()}
    ║ {k}SHA512 {h}: {hashlib.sha512(text.encode()).hexdigest()}
    ╚════════════════════════════════════════════╝
    """)

# 🔥 7. PASSWORD GENERATOR
def password_gen():
    clear()
    print(f"{h}🔑 PASSWORD GENERATOR{r}")
    length = int(input(f"{k}📌 Panjang password (default 12): {r}") or "12")
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    pw = ''.join(random.choice(chars) for _ in range(length))
    print(f"""
    {h}╔════════════════════════════════════════════╗
    ║            PASSWORD GENERATED               ║
    ╠════════════════════════════════════════════╣
    ║ {k}Password {h}: {pw}
    ║ {k}Panjang  {h}: {length}
    ╚════════════════════════════════════════════╝
    """)

# 🔥 8. PHONE GENERATOR
def phone_gen():
    clear()
    print(f"{h}📱 PHONE NUMBER GENERATOR{r}")
    prefix = input(f"{k}📌 Prefix (62): {r}") or "62"
    count = int(input(f"{k}📌 Jumlah (default 10): {r}") or "10")
    print(f"\n{k}📱 Generating {count} numbers...{r}")
    for i in range(count):
        num = prefix + ''.join(str(random.randint(0,9)) for _ in range(10))
        print(f"    {h}✅ {num}{r}")

# 🔥 9. EMAIL GENERATOR
def email_gen():
    clear()
    print(f"{h}📧 EMAIL GENERATOR{r}")
    count = int(input(f"{k}📌 Jumlah (default 10): {r}") or "10")
    domains = ["gmail.com", "yahoo.com", "outlook.com", "protonmail.com", "hotmail.com"]
    print(f"\n{k}📧 Generating {count} emails...{r}")
    for i in range(count):
        user = ''.join(random.choice(string.ascii_lowercase) for _ in range(8))
        domain = random.choice(domains)
        print(f"    {h}✅ {user}@{domain}{r}")

# 🔥 10. HTTP STATUS
def http_status():
    clear()
    print(f"{h}📄 HTTP STATUS CHECKER{r}")
    url = input(f"{k}📌 Masukkan URL: {r}")
    if not url.startswith("http"):
        url = "https://" + url
    try:
        r = requests.get(url, timeout=10, headers={"User-Agent": "Mozilla/5.0"})
        print(f"""
    {h}╔════════════════════════════════════════════╗
    ║            HTTP STATUS                      ║
    ╠════════════════════════════════════════════╣
    ║ {k}URL     {h}: {url}
    ║ {k}Status  {h}: {r.status_code}
    ║ {k}Reason  {h}: {r.reason}
    ║ {k}Server  {h}: {r.headers.get('Server', '-')}
    ║ {k}Type    {h}: {r.headers.get('Content-Type', '-')}
    ╚════════════════════════════════════════════╝
        """)
    except Exception as e:
        print(f"{m}❌ Error: {e}{r}")

# 🔥 11. WEBSITE INFO
def website_info():
    clear()
    print(f"{h}🔍 WEBSITE INFO{r}")
    url = input(f"{k}📌 Masukkan URL: {r}")
    if not url.startswith("http"):
        url = "https://" + url
    host = urlparse(url).hostname
    try:
        ip = socket.gethostbyname(host)
        print(f"""
    {h}╔════════════════════════════════════════════╗
    ║            WEBSITE INFO                     ║
    ╠════════════════════════════════════════════╣
    ║ {k}Hostname {h}: {host}
    ║ {k}IP       {h}: {ip}
    ║ {k}Domain   {h}: {'.'.join(host.split('.')[-2:])}
    ╚════════════════════════════════════════════╝
        """)
    except Exception as e:
        print(f"{m}❌ Error: {e}{r}")

# 🔥 12. PORT SCANNER
def port_scanner():
    clear()
    print(f"{h}🔍 PORT SCANNER{r}")
    target = input(f"{k}📌 Masukkan IP: {r}")
    ports = [21, 22, 23, 25, 53, 80, 110, 143, 443, 3306, 3389, 8080]
    print(f"\n{k}🔍 Scanning ports...{r}")
    open_ports = []
    for port in ports:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(1)
            if s.connect_ex((target, port)) == 0:
                print(f"    {h}✅ Port {port}: OPEN{r}")
                open_ports.append(port)
            else:
                print(f"    {a}❌ Port {port}: CLOSED{r}")
            s.close()
        except:
            pass
    print(f"\n{h}✅ Open ports: {', '.join(map(str, open_ports)) if open_ports else 'None'}{r}")

# 🔥 13. DNS LOOKUP
def dns_lookup():
    clear()
    print(f"{h}🔍 DNS LOOKUP{r}")
    domain = input(f"{k}📌 Masukkan domain: {r}")
    try:
        import dns.resolver
        answers = dns.resolver.resolve(domain, 'A')
        print(f"""
    {h}╔════════════════════════════════════════════╗
    ║            DNS LOOKUP                      ║
    ╠════════════════════════════════════════════╣
    ║ {k}Domain {h}: {domain}
    ║ {k}IPs    {h}:""")
        for rdata in answers:
            print(f"║           {rdata.address}")
        print(f"    ╚════════════════════════════════════════════╝")
    except Exception as e:
        print(f"{m}❌ Error: {e}{r}")

# 🔥 14. WHOIS LOOKUP
def whois_lookup():
    clear()
    print(f"{h}📄 WHOIS LOOKUP{r}")
    domain = input(f"{k}📌 Masukkan domain: {r}")
    try:
        import whois
        w = whois.whois(domain)
        print(f"""
    {h}╔════════════════════════════════════════════╗
    ║            WHOIS LOOKUP                    ║
    ╠════════════════════════════════════════════╣
    ║ {k}Domain     {h}: {w.domain_name}
    ║ {k}Registrar  {h}: {w.registrar}
    ║ {k}Creation   {h}: {w.creation_date}
    ║ {k}Expiration {h}: {w.expiration_date}
    ║ {k}Name Server{h}: {w.name_servers}
    ╚════════════════════════════════════════════╝
        """)
    except Exception as e:
        print(f"{m}❌ Error: {e}{r}")

# 🔥 15. QR CODE GENERATOR
def qr_generator():
    clear()
    print(f"{h}📱 QR CODE GENERATOR{r}")
    data = input(f"{k}📌 Masukkan data: {r}")
    try:
        import qrcode
        img = qrcode.make(data)
        img.save("qrcode.png")
        print(f"""
    {h}╔════════════════════════════════════════════╗
    ║            QR CODE GENERATED               ║
    ╠════════════════════════════════════════════╣
    ║ {k}File {h}: qrcode.png
    ║ {k}Data {h}: {data}
    ╚════════════════════════════════════════════╝
        """)
        os.system("xdg-open qrcode.png")
    except Exception as e:
        print(f"{m}❌ Error: {e}{r}")

# 🔥 16. SPAM REPORT WA
def spam_report():
    clear()
    print(f"{h}💀 SPAM REPORT WA{r}")
    print(f"{k}===================================={r}")
    
    if not os.path.exists("spam-pairing.js"):
        print(f"{m}❌ File spam-pairing.js tidak ditemukan!{r}")
        print(f"{k}📌 Buat file spam-pairing.js terlebih dahulu{r}")
        return
    
    target = input(f"{k}📱 Target (628xxx): {r}")
    total = input(f"{k}📊 Jumlah Report per Bot: {r}")
    bot = input(f"{k}🤖 Jumlah Bot (1-10): {r}")
    
    print(f"\n{k}🚀 Menjalankan {bot} bot...{r}")
    print(f"{k}📌 Masukkan pairing code di WhatsApp Settings > Perangkat Tertaut > Tautkan Perangkat > Kode 8 Digit{r}")
    print(f"{k}===================================={r}\n")
    
    subprocess.run(["node", "spam-pairing.js", target, total, bot])

# 🔥 MAIN
def main():
    while True:
        menu()
        pilihan = input(f"\n    {h}[{m}>{h}]{k} Pilih [0-16] : {r}")
        
        if pilihan == '0':
            clear()
            print(f"{h}✅ Terima kasih telah menggunakan ANONYMOUS Tools!{r}")
            break
        elif pilihan == '1':
            phone_info()
        elif pilihan == '2':
            ip_info()
        elif pilihan == '3':
            username_osint()
        elif pilihan == '4':
            my_ip()
        elif pilihan == '5':
            url_shortener()
        elif pilihan == '6':
            hash_gen()
        elif pilihan == '7':
            password_gen()
        elif pilihan == '8':
            phone_gen()
        elif pilihan == '9':
            email_gen()
        elif pilihan == '10':
            http_status()
        elif pilihan == '11':
            website_info()
        elif pilihan == '12':
            port_scanner()
        elif pilihan == '13':
            dns_lookup()
        elif pilihan == '14':
            whois_lookup()
        elif pilihan == '15':
            qr_generator()
        elif pilihan == '16':
            spam_report()
        else:
            print(f"{m}❌ Pilihan tidak valid!{r}")
            time.sleep(1)
        input(f"{k}Tekan Enter untuk kembali...{r}")

if __name__ == "__main__":
    main()
