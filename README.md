# Stock News Alert

Tracks daily price movement of a stock and sends a WhatsApp alert with the top 3 related news articles when the price changes by more than 5%. Built to run as a scheduled script.

---

## How it works

1. Fetches the last two closing prices from the [AlphaVantage API](https://www.alphavantage.co/)
2. Calculates the percentage change between yesterday and the day before
3. If the change exceeds ±5%, fetches the 3 most recent news articles from [NewsAPI](https://newsapi.org/)
4. Sends each article as a WhatsApp message via [Twilio](https://www.twilio.com/)

---

## Prerequisites
- Python 3.10+
- An [AlphaVantage](https://www.alphavantage.co/) account (free tier)
- A [NewsAPI](https://newsapi.org/) account (free tier)
- A [Twilio](https://www.twilio.com/) account with WhatsApp sandbox enabled
  — join the sandbox by sending `join <your-sandbox-word>` to `+14155238886` on WhatsApp

---
## Stack

- `requests` — API calls to AlphaVantage and NewsAPI
- `twilio` — WhatsApp messaging
- `python-dotenv` — environment variable management

---

## Installation

```bash
git clone https://github.com/Noan-abidostricot/stock-news-alert.git
cd stock-news-alert
pip install -r requirements.txt
```

---

## Configuration

Create a `.env` file at the root (see `.env.example`):

```env
API_ALPHAVANTAGE=your_alphavantage_api_key
NEWS_API=your_newsapi_key
ALPHAVANTAGE_ENDPOINT=https://www.alphavantage.co/query
NEWS_ENDPOINT=https://newsapi.org/v2/everything
TWILIO_SID=your_twilio_account_sid
TWILIO_TOKEN=your_twilio_auth_token
TWILIO_FROM=whatsapp:+14155238886
TWILIO_TO=whatsapp:+your_number
```

To change the tracked stock, edit these two lines in `main.py`:

```python
STOCK = "TSLA"
COMPANY_NAME = "Tesla Inc"
```

---

## Usage

```bash
python main.py
```

**To run it automatically every day at market close**, add a cron job (Linux/macOS):

```bash
0 18 * * 1-5 /usr/bin/python3 /path/to/main.py
```

`1-5` limits execution to weekdays only — no point checking on weekends when markets are closed.

---

## Example alert

```
📉 Tesla Inc went down by -6.43%

Title: Tesla sales drop amid Musk controversy
Description: Tesla's quarterly deliveries fell short of analyst expectations...
Link: https://...
```

---

## Notes

AlphaVantage's free tier is limited to 25 requests per day. For a single stock checked once a day, this is more than enough. If you want to track multiple stocks, keep that limit in mind.

---

## Author

**Noan Abidos-Tricot** — Python developer specializing in web scraping and automation.
[GitHub](https://github.com/Noan-abidostricot) · [Malt](https://www.malt.fr/profile/noanabidostricot)
