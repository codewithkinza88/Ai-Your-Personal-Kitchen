# 🍽️ SavorAI — Grok Recipe Studio

A polished Streamlit cooking assistant powered by Grok.

## Features

### 🥘 Build a Recipe
Enter a recipe name and get:
- exact quantities
- servings
- prep/cook/total time
- preparation steps
- numbered cooking roadmap
- heat/temperature guidance
- visual doneness cues
- mistakes and fixes
- substitutions
- serving suggestions

### 🧺 What's In My Kitchen?
Paste the ingredients you already have. The app:
1. Organizes them into categories.
2. Analyzes combinations.
3. Suggests 4–6 realistic meals.
4. Identifies missing ingredients.
5. Ranks the best match.
6. Lets the user select an option.
7. Generates the complete measured recipe.

## Files

```text
AI_Recipe_Roadmap_Pro/
├── app.py
├── grok_client.py
├── prompts.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Run locally

```bash
python -m venv .venv
```

Windows:
```bash
.venv\Scripts\activate
```

macOS/Linux:
```bash
source .venv/bin/activate
```

Install:
```bash
pip install -r requirements.txt
```

Create `.env` from `.env.example` and add your xAI key:

```text
XAI_API_KEY=your_real_key
XAI_MODEL=grok-4.6
```

Run:

```bash
streamlit run app.py
```

## Deploy

Push the project to GitHub and deploy `app.py` on Streamlit Community Cloud.

Add the API key through Streamlit Secrets rather than committing it:

```toml
XAI_API_KEY = "your_real_key"
XAI_MODEL = "grok-4.6"
```

Never upload `.env` or your API key to GitHub.

## Architecture

`app.py` → UI and orchestration  
`prompts.py` → prompt construction  
`grok_client.py` → API communication

This keeps the interface, AI instructions, and API layer separated so future features are easier to add.

## Design

The UI uses Streamlit containers, columns, tabs, and custom CSS for a responsive, card-based cooking dashboard.
