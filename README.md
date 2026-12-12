# tulln-qr-infoseiten

Mobilfreundliche QR-Code-Infoseiten für lokale Betriebe.

## Projektstruktur

- `website/` enthält die Beispielseite für den Heuriger Musterhof Tulln.
- `website/vorlage/` enthält eine kopierbare Vorlage für weitere Betriebe.
- `assistent/` ist für Antigravity-Dateien vorgesehen.
- `qr_generator.py` erstellt QR-Codes als PNG und SVG.

## QR-Code erstellen

```powershell
python -m pip install -r requirements.txt
python qr_generator.py
```

Gib eine vollständige `http://`- oder `https://`-URL ein. Die Dateien werden im Ordner `qr-codes/` abgelegt; der Dateiname basiert auf dem Hostnamen.
