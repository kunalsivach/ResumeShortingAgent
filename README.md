# Python AI Agent Starter

A minimal command-line chat agent using the OpenAI API. It does not have tools
or permission to perform actions on your computer.

## Setup

Requires Python 3.9 or newer.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Add your API key to `.env`:

```dotenv
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=gpt-4.1-mini
```

Then start the agent:

```bash
python agent.py
```

Type `exit` or `quit` to stop. The `.env` file is excluded from Git; do not
share or commit your API key. Change `OPENAI_MODEL` in `.env` to use another
model available to your API account.
