# COVID-19 Data

A Streamlit app where you log in, browse and edit COVID-19 data for countries, see it on a dashboard, and ask an AI questions about it. It's for anyone who wants a quick way to explore the numbers.

**Data:** https://disease.sh/v3/covid-19/countries

## Run it

```
python -m pip install -r requirements.txt
python fetch_data.py
python load_data.py
streamlit run main.py
```

To use the Ask AI page, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and put your Groq key in quotes:

```
AI_API_KEY = "your-key-here"
```

Never upload that file. It's gitignored.

## What is in it

| File | Job |
|---|---|
| `fetch_data.py` | gets the data from the API and saves `DATA/raw.csv` |
| `load_data.py` | copies it into the database |
| `main.py`, `pages/` | the Streamlit app |
| `app_model/` | the code: database, users, data, login state, AI |
| `tests/` | pytest tests (run `python -m pytest`) |

## If Ask AI doesn't work

| You see | Fix |
|---|---|
| "This page needs an API key" | add your key to `.streamlit/secrets.toml` in quotes, then restart |
| `404 ... model does not exist` | change the model name in `app_model/ai.py` to a current one |
| `401 Incorrect API key` | make a new key at console.groq.com/keys |
| `no such table: records` | run `python load_data.py` |
