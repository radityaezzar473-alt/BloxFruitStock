import json
import urllib.request

WEBHOOK_URL = "https://discord.com/api/webhooks/1530649149534634064/-tOTSu45keEC35wZFmz6sDVc9hadmvfQ9UPzOfr1tD-OR_2a8hBBfQeouhtXOutUtVSr"
API_URL = "https://blox-fruits-api.vercel.app/api/stock"

try:
    req = urllib.request.Request(
        API_URL, headers={"User-Agent": "Mozilla/5.0"}
    )
    with urllib.request.urlopen(req) as response:
        data = json.loads(response.read().decode())

    normal_fruits = ", ".join(
        [f"**{f['name']}**" for f in data.get("normal", [])]
    )
    mirage_fruits = ", ".join(
        [f"**{f['name']}**" for f in data.get("mirage", [])]
    )

    payload = {
        "embeds": [
            {
                "title": "🍎 Blox Fruits Live Stock Update",
                "color": 16766720,
                "fields": [
                    {
                        "name": "🛒 Normal Dealer",
                        "value": normal_fruits or "Tidak ada data",
                    },
                    {
                        "name": "🏝️ Mirage Dealer",
                        "value": mirage_fruits or "Tidak ada data",
                    },
                ],
                "footer": {"text": "Diupdate otomatis oleh GitHub Cloud"},
            }
        ]
    }

    req_webhook = urllib.request.Request(
        WEBHOOK_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "User-Agent": "Mozilla/5.0",
        },
    )
    urllib.request.urlopen(req_webhook)
    print("Berhasil kirim ke Discord!")
except Exception as e:
    print(f"Error: {e}")
  
