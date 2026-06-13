import os
import requests
from bs4 import BeautifulSoup
import smtplib
from email.mime.text import MIMEText
from datetime import datetime

EMAIL_USER = os.environ["EMAIL_USER"]
EMAIL_PASS = os.environ["EMAIL_PASS"]
EMAIL_TO = os.environ["EMAIL_TO"]


def scrape_bbc():
    url = "https://www.bbc.com/news"
    soup = BeautifulSoup(requests.get(url).text, "html.parser")

    items = []

    for h in soup.select("h2")[:3]:
        title = h.get_text(strip=True)

        items.append({
            "title": title,
            "source": "BBC",
            "url": url,
            "time": datetime.now().strftime("%H:%M")
        })

    return items


def scrape_reuters():
    url = "https://www.reuters.com/world/"
    soup = BeautifulSoup(requests.get(url).text, "html.parser")

    items = []

    for h in soup.select("h3")[:3]:
        title = h.get_text(strip=True)

        items.append({
            "title": title,
            "source": "Reuters",
            "url": url,
            "time": datetime.now().strftime("%H:%M")
        })

    return items


def scrape_hindu():
    url = "https://www.thehindu.com/news/"
    soup = BeautifulSoup(requests.get(url).text, "html.parser")

    items = []

    for h in soup.select("h3")[:3]:
        title = h.get_text(strip=True)

        items.append({
            "title": title,
            "source": "The Hindu",
            "url": url,
            "time": datetime.now().strftime("%H:%M")
        })

    return items


def build_html(headlines):

    html = """
    <html>
    <body>
    <h2>📰 Morning News Digest</h2>
    <table border="1" cellpadding="8">
    <tr>
    <th>Headline</th>
    <th>Source</th>
    <th>Published</th>
    </tr>
    """

    for item in headlines:
        html += f"""
        <tr>
            <td><a href="{item['url']}">{item['title']}</a></td>
            <td>{item['source']}</td>
            <td>{item['time']}</td>
        </tr>
        """

    html += "</table></body></html>"

    return html


def send_email(html):

    msg = MIMEText(html, "html")
    msg["Subject"] = "Morning News Digest"
    msg["From"] = EMAIL_USER
    msg["To"] = EMAIL_TO

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(EMAIL_USER, EMAIL_PASS)
        server.send_message(msg)


def main():
    headlines = (
        scrape_bbc() +
        scrape_reuters() +
        scrape_hindu()
    )

    html = build_html(headlines)
    send_email(html)

    print("Digest sent")


if __name__ == "__main__":
    main()