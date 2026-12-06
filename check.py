import os, sys, requests

url = os.environ["PAGE_URL"]
keyword = os.environ["KEYWORD"].lower()
token = os.environ["TELEGRAM_TOKEN"]
chat_id = os.environ["TELEGRAM_CHAT_ID"]

def send(text):
    requests.post(
        f"https://api.telegram.org/bot{token}/sendMessage",
        data={"chat_id": chat_id, "text": text},
        timeout=30,
    )

if os.path.exists("found.txt"):
    sys.exit(0)  # already alerted

try:
    r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
    ok = r.status_code == 200
    html = r.text.lower()
except Exception as e:
    ok, html = False, ""

if not ok:
    if not os.path.exists("failed.txt"):
        send("⚠️ Ticket checker can't load the page (blocked or down). I'll tell you when it works again.")
        open("failed.txt", "w").write("1")
    print("Fetch failed")
    sys.exit(0)

if os.path.exists("failed.txt"):
    os.remove("failed.txt")

if keyword in html:
    send(f"🎟️ '{keyword}' found! Check now: {url}")
    open("found.txt", "w").write("found")
    print("Alert sent")
else:
    print("Not yet")
