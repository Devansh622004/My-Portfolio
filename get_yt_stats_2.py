import urllib.request
import re

url = "https://youtube.com/@brawlstarsbychaos"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    html = urllib.request.urlopen(req).read().decode('utf-8')
    # Use robust regex for standard YouTube meta tags or JSON LD
    text_content = re.sub(r'<[^>]+>', '', html)
    matches = re.findall(r'(\d+(?:,\d+)*(?:\.\d+)?[KM]?\s+subscribers)', text_content, re.IGNORECASE)
    view_matches = re.findall(r'(\d+(?:,\d+)*(?:\.\d+)?[KM]?\s+views)', text_content, re.IGNORECASE)
    with open("stats.txt", "w", encoding="utf-8") as f:
        f.write("Subs:\n")
        f.write("\n".join(list(set(matches))[:5]) + "\n")
        f.write("Views:\n")
        f.write("\n".join(list(set(view_matches))[:5]) + "\n")
except Exception as e:
    print(e)
