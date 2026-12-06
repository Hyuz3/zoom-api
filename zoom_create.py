
import os
from pathlib import Path
import requests
from dotenv import load_dotenv

# ① 認証情報を読み込む
load_dotenv(Path(__file__).parent / ".env")

ACCOUNT_ID = os.getenv("ZOOM_ACCOUNT_ID")
CLIENT_ID = os.getenv("ZOOM_CLIENT_ID")
CLIENT_SECRET = os.getenv("ZOOM_CLIENT_SECRET")

# ② アクセストークンを取得
token_response = requests.post(
    "https://zoom.us/oauth/token",
    params={
        "grant_type": "account_credentials",
        "account_id": ACCOUNT_ID
    },
    auth=(CLIENT_ID, CLIENT_SECRET),
    timeout=30
)

if not token_response.ok:
    print("エラー詳細:", token_response.text)
    exit()
access_token = token_response.json()["access_token"]

# ③ Zoomミーティングを作成
response = requests.post(
    "https://api.zoom.us/v2/users/me/meetings",
    headers={
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    },
    json={
        "topic": "Zoom API テスト会議",
        "type": 1,
        "settings": {
            "waiting_room": True
        }
    },
    timeout=30
)

response.raise_for_status()
meeting = response.json()

# ④ 会議情報を表示
print("Zoomミーティングの作成に成功しました！")
print("ミーティングID:", meeting["id"])
print("パスワード:", meeting.get("password", "設定なし"))
print("参加URL:", meeting["join_url"])
