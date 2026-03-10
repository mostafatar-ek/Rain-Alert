# Rain Alert

A simple Python script that checks the weather forecast (via OpenWeatherMap) and sends you an email reminder if rain is expected soon.

## What it does

- Calls the OpenWeatherMap **forecast** endpoint for a configured latitude/longitude
- Looks through the next forecast items returned (configured as `cnt=4`)
- If any weather condition code is `< 700` (rain/snow/etc.), it sends an email:
  - SMTP server: `smtp.gmail.com:587`
  - Message: `"Bring an umberlla"`

## Requirements

- Python 3.x
- `requests`

Install dependencies:

```bash
pip install requests
```

## Setup

Open `main.py` and fill in your credentials/settings:

- `api_key` → your OpenWeatherMap API key
- `my_email` + `password` → the sending email credentials (Gmail in current script)
- `LAT` / `LONG` → location coordinates
- `to_addrs` (currently hardcoded) → the recipient email address

### Notes for Gmail SMTP
If you use Gmail:
- You may need to use an **App Password** (recommended), not your normal login password.
- Ensure SMTP access is allowed for your account configuration.

## Run

```bash
python main.py
```

If rain (or other precipitation-like conditions) is detected in the forecast window, an email will be sent.

## Customization ideas

- Change `cnt` to check a larger time window (more forecast entries)
- Improve the email content (subject/body formatting)
- Move secrets to environment variables instead of hardcoding
- Add SMS alerts (the file has placeholders for Twilio credentials, but SMS is not implemented yet)

## Project structure

- `main.py` — main script
- `.gitignore`

## Disclaimer

This repository currently contains placeholder secrets like `"YOUR API"` / `"YOUR EMAIL"`. Do **not** commit real API keys or passwords to a public repository—use environment variables or a `.env` file instead.
