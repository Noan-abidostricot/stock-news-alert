import requests
from twilio.rest import Client
from dotenv import load_dotenv
import os
import logging
import sys

load_dotenv()
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger(__name__)

STOCK = "TSLA"
COMPANY_NAME = "Tesla Inc"
API_ALPHAVANTAGE = os.getenv("API_ALPHAVANTAGE")
NEWS_API = os.getenv("NEWS_API")
ALPHAVANTAGE_ENDPOINT = os.getenv("ALPHAVANTAGE_ENDPOINT")
NEWS_ENDPOINT = os.getenv("NEWS_ENDPOINT")
TWILIO_SID = os.getenv("TWILIO_SID")
TWILIO_TOKEN = os.getenv("TWILIO_TOKEN")
TWILIO_FROM = os.getenv("TWILIO_FROM")
TWILIO_TO = os.getenv("TWILIO_TO")

parameters1 = {
    "function": "TIME_SERIES_DAILY",
    "symbol": STOCK,
    "apikey": API_ALPHAVANTAGE,
}

# Validation avant toute initialisation
if not all([API_ALPHAVANTAGE, NEWS_API, ALPHAVANTAGE_ENDPOINT,
            NEWS_ENDPOINT, TWILIO_SID, TWILIO_TOKEN, TWILIO_FROM, TWILIO_TO]):
    logger.error("Missing environment variables. Check your .env file.")
    sys.exit(1)

client = Client(TWILIO_SID, TWILIO_TOKEN)  # après validation




try:
    response_alphavantage = requests.get(ALPHAVANTAGE_ENDPOINT, params=parameters1)
    response_alphavantage.raise_for_status()
except requests.exceptions.RequestException as e:
    logger.error(f"AlphaVantage API error: {e}")
    sys.exit(1)

data_stock = response_alphavantage.json()
daily_data = data_stock["Time Series (Daily)"]
dates = list(daily_data.keys())

yesterday = dates[0]
day_before = dates[1]
yesterday_close = float(daily_data[yesterday]["4. close"])
day_before_close = float(daily_data[day_before]["4. close"])
difference = yesterday_close - day_before_close

percentage_change = (difference / day_before_close) * 100


parameters2 = {
    "q": COMPANY_NAME,
    "sortBy": "publishedAt",
    "apiKey": NEWS_API,
}


if abs(percentage_change) >= 5:
    try:
        response_news = requests.get(NEWS_ENDPOINT, params=parameters2)
        response_news.raise_for_status()
        data_news = response_news.json()
    except requests.exceptions.RequestException as e:
        logger.error(f"News API error: {e}")
        sys.exit(1)
    if percentage_change > 0:
        emoji = "📈"
        action = "went up"
    else:
        emoji = "📉"
        action = "went down"
    for article in data_news["articles"][:3]:
        message_body = (
            f"{emoji} {COMPANY_NAME} {action} by {percentage_change:.2f}%\n\n"
            f"Title: {article['title']}\n"
            f"Description: {article['description']}\n"
            f"Link: {article['url']}"
        )
        try:
            client.messages.create(from_=TWILIO_FROM, to=TWILIO_TO, body=message_body)
            logger.info("WhatsApp message sent successfully")
        except Exception as e:
            logger.error(f"Failed to send WhatsApp message: {e}")
else:
    logger.info(f"No significant change: {percentage_change:.2f}%. No alert sent.")
