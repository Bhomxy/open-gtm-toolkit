# Setup and deployment

## Offline
Download the repository ZIP, unzip and open `web/index.html`. Click Research Studio. No credentials required. For browser storage and clipboard compatibility use `python3 -m http.server 8000 --bind 127.0.0.1 --directory web` and visit `http://127.0.0.1:8000`.

## Claude API (optional)
Create an API key in your Anthropic Console and select an available model ID from its model list. In a local terminal, run `export ANTHROPIC_API_KEY` after setting the value securely (avoid shell history), set `CLAUDE_MODEL` to the available model ID, then `python3 server.py`. Open `http://127.0.0.1:8765/suite.html`. Never commit credentials. API billing is separate from Claude subscriptions. Each request sends your provided text to Anthropic; do not send private data. The server is local only and not suitable for public deployment. Live API calls have not been tested.

## Static public demo
In GitHub Settings > Pages, deploy from main branch, root directory. The root landing page links to the dashboard. Wait for GitHub to report deployment success, then open the provided URL. GitHub Pages cannot run the Python bridge; the static version supports offline tools and prompt generation only. Pages has not been enabled or verified yet.

## Testing
`node web/engine.test.js`, `node web/suite-engine.test.js`, and `python3 -m unittest discover -s tests -v`. Manually test file upload, clipboard, export, navigation and Claude error states. Import the n8n workflow and compare scores. No production validation is claimed.
