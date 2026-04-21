import urllib.request
import re

url = "https://youtube.com/@brawlstarsbychaos"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    html = urllib.request.urlopen(req).read().decode('utf-8')
    subs = re.search(r'"subscriberCountText":\{"accessibility":\{"accessibilityData":\{"label":"([^"]+)"\}\}', html)
    sub_text = subs.group(1) if subs else "Not Found"
    
    # Just grab anything around "subscribers" to be safe
    all_subs = re.findall(r'(.{0,30}subscribers.{0,30})', html, re.IGNORECASE)
    
    with open("stats.txt", "w", encoding="utf-8") as f:
        f.write(f"Subs Strict: {sub_text}\n")
        for s in all_subs[:5]:
            f.write(s + "\n")
            
except Exception as e:
    with open("stats.txt", "w", encoding="utf-8") as f:
        f.write(f"Error: {e}\n")
