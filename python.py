import requests
from pprint import pprint
from config import API_KEY

# url = f"https://newsapi.org/v2/everything?q=python&searchIn=title&from=2025-11-20&sortBy=publishedAt&apiKey={API_KEY}"

url = (
    "https://newsapi.org/v2/everything?"
    "q=python+language&"
    "searchIn=title,description&"
    "from=2025-12-01&"
    "to=2025-12-02&"
    "language=en&"
    f"apiKey={API_KEY}"
)

responce = requests.get(url)
content_dict = responce.json()
# print(type(content_dict))

pprint(content_dict)
# print(content_dict["articles"][0]["title"])
