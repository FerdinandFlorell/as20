#!/bin/bash
#
#Detta skript presenterar enhetens flöjande data (RECON):
#Kärversion, Värdenamn och Arkitektur
#Proccesor (CPU)
#PCI-Enheter
#USB-Enheter
#Nätverksinformation
#
#Author: Ferdinand Florell
#Last Update: 2026-12-08


#resnar ut skärmen, skriver tittlen, ger datumet och tiden som datan generarades.
clear
echo "========================================"
echo "SYSTEMINFO - LINUX"
echo "Genererad: $(date "+%Y-%m-%d %H:%M:%S")"
echo "========================================"
echo ""
echo ""

#hämtar data för nuvarande användare, grupper och konton med inloggningsshell
echo "========================================"
echo "Användare och behörigheter"
echo "========================================"
echo "Nuvarande användare: $USER"
id
grep 'sh$' /etc/passwd
echo ""

#hämtar kärversion, Värdenamn och Aritektur data
echo "========================================"
echo "Kärnversion, Värdenamn och Arkitektur"
echo "========================================"
uname -a
echo ""

#hämtar Proccesor data
echo "========================================"
echo "Proccesor (CPU)"
echo "========================================"
lscpu
echo ""

#hämtar data för totalt, använt, ledigt RAM-minne och swap-utrymme, sedan gör det human-readable
echo "========================================"
echo "RAM-minne"
echo "========================================"
free -h
echo ""

#hämtar Diskutrymme data och gör det human-readable, sedan filterar bort virtuella systemminnen
echo "========================================"
echo "Diskutrymme"
echo "========================================"
df -h -x  tmpfs -x devtmpfs
echo ""

#hämtar PCI-Enheters data
echo "========================================"
echo "PCI-Enheter"
echo "========================================"
lspci
echo ""

#hämtar USB-Enheters data
echo "========================================"
echo "USB-Enheter"
echo "========================================"
lsusb
echo ""

#hämtar nätverksinformations data
echo "========================================"
echo "Nätverksinfo"
echo "========================================"
ip -br a
echo ""

#hämtar data för standardgateway (Router) 
echo "Standardgateway (Router)"
ip r | grep default
echo ""

#hämtar publika IP-adressen (med timeout och felhantering för offline-läge)
echo "Publik IP-adress"
curl -fsS --max-time 10 ifconfig.me || echo "(kunde inte hämta publik IP-adress)"
echo ""
echo ""

#hämtar data för öppna portar och anslutningar
echo "Öppna portar och anslutingar"
ss -tuln
echo ""


