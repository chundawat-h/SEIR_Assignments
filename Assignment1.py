import sys
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

if len(sys.argv)!= 3:
    print("unable to fetchh")
    sys.exit(1)

url1 = sys.argv[1]
url2 = sys.argv[2]

try:
    response1 = requests.get(url1,timeout=15)
    response2= requests.get(url2,timeout=15)
except Exception as e:
    print(e)
    sys.exit(1)


soup1 = BeautifulSoup(response1.text, "html.parser")
soup2 = BeautifulSoup(response2.text, "html.parser")

#assignment1 of printing title , body text and links
#1 page titles

title1 = "" 
title2 = ""
if soup1.title and soup1.title.string:
    title1 = soup1.title.string.strip()
if soup2.title and soup2.title.string:
    title2 = soup2.title.string.strip()

#2 body of the page
#first we'll remove tags before extracting text only

for i in soup1(["script","style","noscript"]):
    i.extract()
for i in soup2(["script","style","noscript"]):
    i.extract()

bodyText1 = ""
bodyText2 = ""
if soup1.body:
    bodyText1 = " ".join(soup1.body.stripped_strings)
if soup2.body:
    bodyText2 = " ".join(soup2.body.stripped_strings)

#links

links1 = set()
for a in soup1.find_all("a",href = True):
    links1.add(urljoin(url1 , a["href"]))


links2 = set()
for a in soup1.find_all("a",href = True):
    links2.add(urljoin(url2, a["href"]))



print("title1:"+title1)
print("body of 1st url:"+ bodyText1)
print("links in this psage 1:")
for link in sorted(links1):
    print(link)

print("\n \ntitle2:"+title2)
print("body of 2nd url:"+ bodyText2)
print()
print("links in this page 2:")
for link in sorted(links2):
    print(link)

def calculateHashForWord(s):
    hash = 0 
    for i in range(len(s)):
        hash += ord(s[i])*(53)**i
    return (hash% (2**64))


def calculateFreqDict(doc):
    freq = {}
    word = []
    for c in doc.lower():
        if c.isalnum():
            word.append(c)
        else:
            if word:
                w="".join(word)
                freq[w] = freq.get(w,0)+1
                word = []
    if word:
            w="".join(word)
            freq[w] = freq.get(w,0)+1
    return freq

def calculateSimhash(freq_dict):
    vec = [0]*64
    for word , count in freq_dict.items():
        h = calculateHashForWord(word)
        for i in range(64):
            bit = (h>>i)&1
            if bit:
                vec[i] += count
            else:
                vec[i]-=count
    res = 0
    for i in range(64):
        if vec[i]>0:
            res = res | (1<<i)
    return res


freq1 = calculateFreqDict(bodyText1)
freq2 = calculateFreqDict(bodyText2)

simhash1 = calculateSimhash(freq1)
simhash2 = calculateSimhash(freq2)

commonBits =( 64 - int(bin(simhash1 ^ simhash2).count("1")))

print(f"SimHash URL1: {simhash1:016x}")
print(f"SimHash URL2: {simhash2:016x}")
print(f"{commonBits} Common bits out of {64}")
