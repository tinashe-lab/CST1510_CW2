# CST150_CSW2

My coursework repo for CST1510 at MDX Dubai. I add to it every week, so there's a bit of everything from Week 8 on.

The big one is my Week 12 project: a Streamlit app where you log in, look at a dataset, edit it, and ask an AI questions about it.

## What the app does

- Log in (passwords are hashed, not saved as plain text)
- Browse the data
- See charts on the Dashboard
- Add, edit and delete records
- Ask an AI stuff about the data

## How to run it

1. Clone the repo and open the project folder.

2. Make a virtual environment and turn it on:

```
python -m venv .venv
.venv\Scripts\Activate.ps1
```

3. Install the libraries:

```
pip install -r requirements.txt
```

4. Load the data:

```
python load_data.py
```

5. Start the app:

```
streamlit run main.py
```

## The AI key

The Ask AI page needs a free Groq key from console.groq.com/keys.

Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and paste your key in:

```
AI_API_KEY = "your-key-here"
```

That file is gitignored, so the key stays on your computer. Don't put keys in the code.

I used Groq because it's free, but OpenAI works too. Just change `AI_PROVIDER` in `app_model/ai.py`.

## Tests

```
pytest -v
```

The AI tests use a fake client, so no key needed.

## What's where

```
app_model/    database, records, users and AI code
pages/        the Streamlit pages
tests/        pytest tests
DATA/         data files
main.py       where the app starts
load_data.py  fills the database
```
