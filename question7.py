import requests
from bs4 import BeautifulSoup
import re

URL = "https://en.wikipedia.org/wiki/Data_science"

# add header so Wikipedia accepts the request
headers = {
    "User-Agent": "Mozilla/5.0"
}

# request page
response = requests.get(URL, headers=headers)

# parse HTML
soup = BeautifulSoup(response.text, "html.parser")

# extract page title
title_tag = soup.find("title")
if title_tag:
    print("Page Title:", title_tag.get_text())
else:
    print("Title not found.")

# find main content div
content = soup.find("div", {"id": "mw-content-text"})

if content:
    paragraphs = content.find_all("p")

    # find first paragraph with at least 50 characters
    for p in paragraphs:
        text = p.get_text().strip()

        if len(text) >= 50:
            # remove citation markers like [1], [2]
            text = re.sub(r"\[\d+\]", "", text)

            print("\nFirst Paragraph:")
            print(text)
            break
else:
    print("Main content not found.")
