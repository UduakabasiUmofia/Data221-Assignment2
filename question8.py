import requests
from bs4 import BeautifulSoup

URL = "https://en.wikipedia.org/wiki/Data_science"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(URL, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")

content = soup.find("div", {"id": "mw-content-text"})

headings_list = []

if content:
    # find all h2 headings inside main content
    h2_tags = content.find_all("h2")

    for h2 in h2_tags:
        heading_text = h2.get_text().strip()

        # remove [edit]
        heading_text = heading_text.replace("[edit]", "").strip()

        # skip unwanted sections
        if any(word in heading_text for word in ["References", "External links", "See also", "Notes"]):
            continue

        headings_list.append(heading_text)

# save headings to file
with open("headings.txt", "w", encoding="utf-8") as f:
    for heading in headings_list:
        f.write(heading + "\n")

print("Headings saved to headings.txt")
