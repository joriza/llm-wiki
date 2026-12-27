# -*- coding: utf-8 -*-
import re
import requests

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124.0 Safari/537.36", "Accept-Language": "es"}
for pid in ["PL7bDnjfHNPPbpyEr7IJzNSYA8qIWVbbPfQ1", "PLmQSUNh0TB0aunJyGAHxVZtq7A75o4RjEUh"]:
    h = requests.get("https://www.youtube.com/playlist?list=" + pid, headers=UA, timeout=30).text
    m = re.search(r"<title>(.*?)</title>", h)
    vids = re.findall(r'"videoId":"([0-9A-Za-z_-]{11})"', h)
    seen = list(dict.fromkeys(vids))
    print(pid, "|", m.group(1) if m else "?", "| videos:", len(seen), "| pBASqUbZgkY:", "pBASqUbZgkY" in seen)
