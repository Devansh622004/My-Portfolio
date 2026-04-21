import urllib.request
import re

url = "https://www.youtube.com/channel/UC7lNRyuLfOpyslHFtlQNr_Q"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    html = urllib.request.urlopen(req).read().decode('utf-8')
    subs = re.search(r'"subscriberCountText":\{"accessibility":\{"accessibilityData":\{"label":"([^"]+)"\}\}', html)
    if subs:
        print(f"Subs: {subs.group(1)}")
    else:
        print("Subs not found")
        
    views = re.findall(r'(\d{1,3}(?:,\d{3})*(?:\.\d+)?(?:K|M)? views)', html)
    print(f"Views: {views[:5]}")
except Exception as e:
    print(f"Error: {e}")
