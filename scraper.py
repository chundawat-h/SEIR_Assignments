import sys
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

if len(sys.argv) != 2:
    print("usage: python3 scraper.py <hostname-or-url>")
    sys.exit(1)

raw = sys.argv[1].strip()
if not raw.startswith("http://") and not raw.startswith("https://"):
    url = "https://" + raw
else:
    url = raw

try:
    response = requests.get(url, timeout=15)
except Exception as e:
    print(e)
    sys.exit(1)

soup = BeautifulSoup(response.text, "html.parser")

#1 page titles
title = "" 

if soup.title and soup.title.string:
    title = soup.title.string.strip()

#2 body of the page
#first we'll remove tags before extracting text only

for i in soup(["script","style","noscript"]):
    i.extract()


bodyText = ""

if soup.body:
    bodyText = " ".join(soup.body.stripped_strings)

#links

links = set()
for a in soup.find_all("a",href = True):
    links.add(urljoin(url , a["href"]))


print("title:"+title)
print("body of url:"+ bodyText)
print("links in this psage :")
for link in sorted(links):
    print(link)
