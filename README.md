![AI-assisted](https://img.shields.io/badge/%F0%9F%A4%96%20AI--assisted-KI--gest%C3%BCtzt-6e40c9?style=flat-square)

# tulln-qr-infoseiten

> **KI-Hinweis:** Dieses Projekt wurde mit KI-Unterstützung erstellt und weiterentwickelt (KI-Coding-Agenten, u. a. GitHub Copilot und Antigravity). Seiten, Skripte und Dokumentation sind KI-generiert und geprüft.

Automatisierte Erstellung und Auslieferung mobilfreundlicher QR-Code-Infoseiten (Speisekarten, Öffnungszeiten, Hofladen-Infos) für lokale Betriebe in Österreich.

Live-Demo (Beispielseite): https://tulln-qr-infoseiten.vercel.app

## Architektur & Workflow

Das Projekt verbindet statische Web-Templates mit einer agentenbasierten Automatisierungs-Pipeline:

1. Outreach & Log-Verwaltung: Strukturierte Kontaktverwaltung (daten/kontakte.md) und E-Mail-Entwürfe mit strikten Freigabe-Gates ("Human-in-the-Loop") und automatischem 10-Tage-Follow-up-Check gesteuert über AGENTS.md.
2. Automatisierte Seitenerstellung: Bei Interesse wird über die GitHub CLI ein Issue an @copilot erzeugt, das auf Basis von website/vorlage/ eine individuelle Seite mit den Betriebsdaten generiert.
3. QR-Code-Generierung & Deployment: qr_generator.py erzeugt druckfertige PNG- und SVG-QR-Codes; neue Seiten werden automatisch über Vercel ausgeliefert.

## Projektstruktur

- AGENTS.md – Regelwerk, Sicherheits-Constraints und Workflow-Anweisungen für KI-Agenten.
- website/ – Beispielseite (Heuriger Musterhof Tulln) sowie generierte Kundenprojekte.
- website/vorlage/ – Kopierbare Vorlage für weitere Betriebe.
- assistent/ – Konfigurations- und Arbeitsdateien für Antigravity.
- qr_generator.py – Python-Skript zur Erstellung von QR-Codes als PNG und SVG.
- daten/ & berichte/ – Kontakt-Logs und automatisierte Tagesberichte.

## QR-Code erstellen

    python -m pip install -r requirements.txt
    python qr_generator.py

Gib eine vollständige http://- oder https://-URL ein. Die Dateien werden im Ordner qr-codes/ abgelegt; der Dateiname basiert auf dem Hostnamen.

## Tech-Stack

- Frontend & Hosting: HTML5, CSS3, Vercel
- Scripting: Python (qrcode)
- AI & Automation: AGENTS.md, GitHub Copilot Issues, GitHub CLI, Gmail-Integration
