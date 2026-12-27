# Systeminfo och Recon-skript för Linux version 1.0

Detta är ett bash-skript som jag har skirvit för att snabbt och smidigt samla in och presentera grundläggande system- och nätverksinformation på användarnes Linux-system.

## Vad gör skriptet?

När skriptet körs så rensas terminalfönstret och sedan presenterar en tidsstämplad rapport.

Rapporten kommer innehålla de följande infomration:

* **Användare och behörigheter:**
  * Visar vilken användare som kör skriptet (`$USER`).
  * Visar användarens UID, GID och grupper (`id`), t.ex. `sudo`-medlemskap.
  * Listar konton med inloggningsshell (`grep 'sh$' /etc/passwd`) — alltså konton som kan logga in, till skillnad från tjänstekonton med `nologin`.
* **System och Kärna:** Visar kärnversion, värdnamn och systemarkitektur.
* **Processor (CPU):** Listar detaljerad information om datorns processor.
* **RAM-minne:** Visar det totala, använt och ledigt minne samt swap-utrymme i ett lättläst format.
* **Diskutrymme:** Presenterar det tillgängliga lagringsutrymme och filtrerar bort temporära och virtuella filsystem.
* **Hårdvara (PCI och USB):** listar upp anslutna PCI-enheter och USB-enheter.
* **Nätverksinformation:**
  * Nätverksgränssnitt och lokala IP-adresser.
  * Hämtar standardgateway/router.
  * Hämtar enhetens publika IP-adress (med 10 sekunders timeout; om anropet misslyckas visas ett tydligt meddelande istället för ett tomt fält).
  * Listar aktiva lyssnande nätverksportar och anslutningar.

## Hur kör jag skriptet?

1. Gör skriptet körbart (detta behövs bara göras första gången): **chmod +x script.sh**
2. Kör skriptet: **./script.sh**

Här visas en skärmdump på hur det ser ut när skriptet körs i terminalen:

![Skärmdump av systeminfo-skriptet](dump.png?v=2)
---
Skapat av **Ferdinand Florell**
