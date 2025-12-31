import requests

query="Artificial_Intelligence"
api="58a66f3898154346b5a68c5a57ba6a5f"

url=f"https://newsapi.org/v2/everything?q={query}&language=en&sortBy=publishedAt&apiKey={api}"

print(url)
r=requests.get(url)
data=r.json()
articles=data["articles"]

for article in articles:
    print(article["title"])
    print(article["url"])

    print("\n*************************\n")
