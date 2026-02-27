#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sys
import logging
import datetime
import webbrowser
from colorama import Fore, Style, init

init(autoreset=True)

DISCORD_LINK = "https://discord.gg/NemMu36HS"

# ================= LOG SYSTEM =================

logging.basicConfig(
    filename="tool.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

def log(action):
    logging.info(action)

# ================= BANNER =================

def banner():
    print(Fore.RED + """
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠋⠁⠀⠀⠈⠉⠙⠻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⡟⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠻⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⡟⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢻⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⡟⠀⠀⠀⠀⠀⢀⣠⣤⣤⣤⣤⣄⠀⠀⠀⠹⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⠁⠀⠀⠀⠀⠾⣿⣿⣿⣿⠿⠛⠉⠀⠀⠀⠀⠘⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⡏⠀⠀⠀⣤⣶⣤⣉⣿⣿⡯⣀⣴⣿⡗⠀⠀⠀⠀⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⡇⠀⠀⠀⡈⠀⠀⠉⣿⣿⣶⡉⠀⠀⣀⡀⠀⠀⠀⢻⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⡇⠀⠀⠸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠇⠀⠀⠀⢸⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⠀⠀⠀⠉⢉⣽⣿⠿⣿⡿⢻⣯⡍⢁⠄⠀⠀⠀⣸⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⡄⠀⠀⠐⡀⢉⠉⠀⠠⠀⢉⣉⠀⡜⠀⠀⠀⠀⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⠿⠁⠀⠀⠀⠘⣤⣭⣟⠛⠛⣉⣁⡜⠀⠀⠀⠀⠀⠛⠿⣿⣿⣿
⡿⠟⠛⠉⠉⠀⠀⠀⠀⠀⠀⠀⠈⢻⣿⡀⠀⣿⠏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠉
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠁⠀⠁
""" + Style.RESET_ALL)

# ================= OSINT =================

def domain_osint():
    domain = input(Fore.YELLOW + "Domain: ")
    log(f"Domain OSINT -> {domain}")

    print(Fore.GREEN + "\n🔎 DOMAIN OSINT LINKLERİ\n")
    print(f"WHOIS        ➜ https://who.is/whois/{domain}")
    print(f"SSL Test     ➜ https://www.ssllabs.com/ssltest/analyze.html?d={domain}")
    print(f"VirusTotal   ➜ https://www.virustotal.com/gui/domain/{domain}")
    print(f"SecurityTrails ➜ https://securitytrails.com/domain/{domain}")
    print()

def ip_osint():
    ip = input(Fore.YELLOW + "IP Address: ")
    log(f"IP OSINT -> {ip}")

    print(Fore.GREEN + "\n🌍 IP OSINT LINKLERİ\n")
    print(f"IP Info      ➜ https://ipinfo.io/{ip}")
    print(f"AbuseIPDB    ➜ https://www.abuseipdb.com/check/{ip}")
    print(f"VirusTotal   ➜ https://www.virustotal.com/gui/ip-address/{ip}")
    print(f"Shodan       ➜ https://www.shodan.io/host/{ip}")
    print()

def username_osint():
    username = input(Fore.YELLOW + "Username: ")
    log(f"Username OSINT -> {username}")

    print(Fore.GREEN + "\n👤 USERNAME OSINT LINKLERİ\n")
    print(f"Instagram    ➜ https://instagram.com/{username}")
    print(f"Twitter (X)  ➜ https://twitter.com/{username}")
    print(f"GitHub       ➜ https://github.com/{username}")
    print(f"Reddit       ➜ https://reddit.com/user/{username}")
    print()

# ================= DISCORD REDIRECT =================

def discord_redirect():
    log("Discord Link Opened")
    print(Fore.MAGENTA + "\n🔱 Discord sunucusu açılıyor...\n")
    webbrowser.open(DISCORD_LINK)

# ================= SYSTEM INFO =================

def system_info():
    log("System Info Viewed")
    print(Fore.CYAN + "\n💻 SYSTEM INFO\n")
    print(f"Platform  ➜ {sys.platform}")
    print(f"Python    ➜ {sys.version}")
    print(f"Time      ➜ {datetime.datetime.now()}")
    print()

# ================= MENU =================

def menu():
    while True:
        print(Fore.CYAN + """
1) Domain OSINT
2) IP OSINT
3) Username OSINT
4) System Info
5) Discord Sunucum🔱
6) Exit
""")

        choice = input(Fore.WHITE + "Seçim: ")

        if choice == "1":
            domain_osint()
        elif choice == "2":
            ip_osint()
        elif choice == "3":
            username_osint()
        elif choice == "4":
            system_info()
        elif choice == "5":
            discord_redirect()
        elif choice == "6":
            print(Fore.RED + "Çıkılıyor...")
            sys.exit()
        else:
            print(Fore.RED + "Geçersiz seçim!")

# ================= MAIN =================

def main():
    os.system("clear")
    banner()
    menu()

if __name__ == "__main__":
    main()
