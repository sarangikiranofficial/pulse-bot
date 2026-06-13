import os
import requests
import smtplib
from email.mime.text import MIMEText

API_KEY = os.environ["OPENWEATHER_API_KEY"]
CITY = os.environ.get("CITY", "Thrissur")
EMAIL_USER = os.environ["EMAIL_USER"]
EMAIL_PASS = os.environ["EMAIL_PASS"]
EMAIL_TO = os.environ["EMAIL_TO"]

print("API KEY LENGTH:", len(API_KEY))
def send_email(subject, body):
    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = EMAIL_USER
    msg["To"] = EMAIL_TO

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(EMAIL_USER, EMAIL_PASS)
        server.send_message(msg)


def get_weather():
    current_url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={CITY}&units=metric&appid={API_KEY}"
    )

    forecast_url = (
        f"https://api.openweathermap.org/data/2.5/forecast"
        f"?q={CITY}&units=metric&appid={API_KEY}"
    )

    current_response = requests.get(current_url, timeout=15)
    forecast_response = requests.get(forecast_url, timeout=15)

    current = current_response.json()
    forecast = forecast_response.json()

    print("CURRENT RESPONSE:")
    print(current)

    print("FORECAST RESPONSE:")
    print(forecast)

    if "main" not in current:
        raise Exception(
            f"Current weather API error.\n"
            f"Status: {current_response.status_code}\n"
            f"Response: {current}"
        )

    if "list" not in forecast:
        raise Exception(
            f"Forecast API error.\n"
            f"Status: {forecast_response.status_code}\n"
            f"Response: {forecast}"
        )

    temp = current["main"]["temp"]

    rain_expected = False

    for item in forecast["list"][:8]:
        weather = item["weather"][0]["main"].lower()

        if "rain" in weather:
            rain_expected = True
            break

    return temp, rain_expected


def main():
    temp, rain = get_weather()

    print(f"Temperature: {temp}°C")
    print(f"Rain Expected: {rain}")

    if temp > 35 or rain:
        body = f"""
Weather Alert

City: {CITY}
Temperature: {temp}°C
Rain Forecast: {rain}
"""

        send_email(
            "⚠️ Weather Alert",
            body
        )

        print("Alert sent")
    else:
        print("No alert needed")


if __name__ == "__main__":
    main()