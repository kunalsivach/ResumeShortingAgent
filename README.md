# Python AI Agent Starter

A command-line agent that extracts text from resume PDFs locally before starting
a chat session using the OpenAI SDK and Chat Completions API.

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
OPENAI_API_BASE=https://api.deepseek.com
OPENAI_MODEL=deepseek-flash
```

Then start the agent. Enter the path to the folder containing resumes when
prompted. The extractor scans that folder and its subfolders, ignores
non-PDF files, and returns a list of dictionaries with each PDF's extracted
text and absolute file path. The agent sends the extracted text to the
configured model, validates the resulting resume profiles with Pydantic, and
prints JSON containing fields such as contact details, skills, projects,
certifications, work experience, and education. Source file paths are retained.
It then asks for a `.txt` job-description path, ranks candidates against the
description with the configured model, and prints each rank, match score,
evidence-based reason, and original resume path. PDF text extraction happens
locally; resume structuring and ranking use the configured API. If the resume
folder has no readable PDFs or the JD path is invalid, the agent explains the
problem and prompts for another path rather than exiting.

```bash
python agent.py
```

Type `exit` or `quit` to stop. The `.env` file is excluded from Git; do not
share or commit your API key. `OPENAI_API_BASE` can point to an OpenAI-compatible
API; for DeepSeek, use `https://api.deepseek.com`. Change `OPENAI_MODEL` in
`.env` to use another model available to that API account.
