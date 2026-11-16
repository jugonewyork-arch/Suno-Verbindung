# Suno-Verbindung

Verbindet Claude mit dem eigenen Suno-Konto über den **offiziellen Suno-MCP-Server (Beta)**:

```
https://api.suno.com/mcp
```

Die Anmeldung läuft über den Suno-Login (OAuth). Es gibt keinen API-Key, kein Passwort
und kein Cookie, das irgendwo gespeichert werden müsste. Erzeugte Songs landen in der
normalen Suno-Bibliothek und verbrauchen die Credits des eigenen Suno-Plans.

## Einrichtung

### Claude (Web, Desktop, Mobile, Cloud-Sitzungen von Claude Code)

1. <https://claude.ai/customize/connectors> öffnen → **+** → **Add custom connector**
2. Name: `Suno`, URL: `https://api.suno.com/mcp`
3. **Connect** wählen, bei Suno anmelden und den Zugriff bestätigen
4. Eine **neue** Sitzung starten – Connectors werden nur beim Sitzungsstart geladen

### Claude Code (lokal im Terminal)

Dieses Repository enthält eine `.mcp.json`, die den Server bereits einträgt. Im
Repository `claude` starten, den Projekt-Server bestätigen und mit `/mcp` bei Suno
anmelden.

Ohne das Repository geht es so:

```
claude mcp add --transport http suno https://api.suno.com/mcp
```

## Was damit geht

Laut Suno und der Berichterstattung zur Beta:

- Songs im Chat erstellen, Text und Stil dabei verfeinern
- Songs aus der eigenen Bibliothek remixen
- Sprachmemos zu vollständigen Tracks ausbauen
- eine gespeicherte Suno-Voice verwenden

Der Server meldet diese Berechtigungen: `library:read`, `library:search`,
`library:write`, `download`, `credits:spend`, `profile:read`.

## Einschränkungen

- Beta mit Early Access: Wer noch nicht freigeschaltet ist, meldet sich über
  <https://suno.com/mcp> an.
- Suno hat bisher keine Rate-Limits und keine Angaben zur Modellauswahl veröffentlicht.
  Stems sind über MCP nicht bestätigt.
- Eigene Connectors können in Claude einen kostenpflichtigen Plan voraussetzen.

## Hook-Video per Code

`video/render.cjs` erzeugt aus einer Audiodatei und einem Hook-Text ein Hochkant-Video
(1080×1920, MP4): Spektrum-Animation im Takt der Musik, Songtext Wort für Wort,
Titel und Fortschrittsbalken. Es läuft unabhängig vom Suno-Connector – die Audiodatei
kann ein aus Suno heruntergeladener Song sein.

```
node video/render.cjs --audio song.mp3 --config video/example.json --out out/hook.mp4 --start 42 --duration 15
```

- `--start` und `--duration` schneiden den Hook aus einem längeren Song (in Sekunden).
  Ohne beide wird die ganze Datei gerendert.
- `video/example.json` legt Titel, Künstler, Farben, Format und die Textzeilen fest.
  Zeilen ohne Zeitangabe werden gleichmäßig verteilt; für genaues Timing
  `{"at": 3.2, "text": "…"}` schreiben (Sekunden ab Clip-Anfang).

### Video für einen Suno-Hook (ohne Song-Download)

Suno-Hooks nehmen ein Video vom eigenen Gerät und legen den gewählten Song selbst
darunter. Das Video braucht also keinen Ton:

```
node video/render.cjs --config video/suno-hook.json --out out/suno-hook-video.mp4 --duration 30 --bpm 120
```

Ohne `--audio` pulsiert die Animation im angegebenen Tempo (`--bpm`). Danach in Suno:
**Create a Hook** → Song wählen → Startpunkt setzen → Video hochladen → optional
**Show Lyrics** → **Post**.

Voraussetzungen: Node.js, `ffmpeg` und Playwright mit Chromium
(`npm install playwright && npx playwright install chromium`).

## Warum kein eigener Server

Suno bietet keine öffentliche Entwickler-API. Inoffizielle Lösungen lesen das
Sitzungs-Cookie aus dem Browser aus oder leiten Anfragen über Drittanbieter. Das
verstößt gegen die Nutzungsbedingungen von Suno, kann das Konto gefährden und bricht
bei jeder Änderung auf Suno-Seite. Der offizielle Server macht das überflüssig.

## Quellen

- [Suno Hilfe: Suno MCP (Beta) mit einem KI-Assistenten verbinden](https://help.suno.com/en/articles/14551425)
- [Glitchwire: Suno Releases Official MCP Server](https://glitchwire.com/news/suno-releases-official-mcp-server-letting-ai-assistants-generate-music-without-t/article.md)
- [Activepieces: Suno MCP – How to Connect It to AI Tools](https://www.activepieces.com/blog/suno-mcp-how-to-connect-it-to-ai-tools-2026-guide)
