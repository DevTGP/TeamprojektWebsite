# Teamprojekt-Aufgaben

Gemeinsamer Feature-Pool des Teamprojekts „Prozedurale Blockwelt“ unter
`https://teamprojekt-aufgaben.devtgp.net`.

- **Features** (Titel, Beschreibung, Module, Abhängigkeiten) liegen in `content/features.json`
  und ändern sich nur per Commit.
- **Status und Zuständige** setzt das Team auf der Seite. Sie liegen auf dem Server in
  `/data/progress.json` im Docker-Volume `teamprojekt-aufgaben-data` und überleben jedes Deployment.

Jeder Push auf `main` läuft durch die Tests und wird danach automatisch auf den Server deployt.

## Aufbau

| Pfad | Inhalt |
|---|---|
| `app/` | Flask-App: Routen, Laden der Inhalte, persistente Fortschrittsdaten |
| `app/static/` | CSS und JavaScript der Seite, `progress-sync.js` gleicht mit dem Server ab |
| `content/` | `features.json`, `team.json`, `progress-seed.json` (Startwert beim allerersten Start) |
| `tests/` | pytest, prüft auch, dass `content/` gültig ist |
| `.github/workflows/deploy.yml` | Tests, danach Deployment per SSH |

## Doku

- [Deployment einrichten](docs/deployment.md)
- [Features pflegen](docs/features-pflegen.md)
- [Lokal entwickeln](docs/lokal-entwickeln.md)
