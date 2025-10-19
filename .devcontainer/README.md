# Dev Container

Questa repo usa un unico Dev Container che funziona anche online (GitHub Codespaces): Python 3.11 + Node.js 22 nello stesso ambiente.

Alla prima apertura:
- Se c’è `requirements.txt`, installa le dipendenze Python.
- Se c’è `package.json`, esegue `npm install`.

## Come usarlo

1. Installa l’estensione “Dev Containers” su VS Code (o apri in GitHub Codespaces).
2. Apri la repo e usa “Dev Containers: Reopen in Container”.
3. Verrà usato automaticamente `.devcontainer/devcontainer.json`.

## Note

- Include estensioni utili (Python, Pylance, Jupyter, ESLint, Prettier).
- Gli step di installazione saltano automaticamente se i file non esistono.
- Personalizza `.devcontainer/devcontainer.json` per aggiungere strumenti o impostazioni.
