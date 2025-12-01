import os
from github import Github
from notion_client import Client
from dotenv import load_dotenv

# .env dosyasındaki şifreleri yükle
load_dotenv()

def test_github():
    print("------------------------------------------------")
    print("1. GitHub Bağlantısı Test Ediliyor...")
    try:
        token = os.getenv("GITHUB_TOKEN")
        g = Github(token)
        user = g.get_user()
        print(f"✅ BAŞARILI! GitHub'a şu kullanıcı olarak bağlandım: {user.login}")
    except Exception as e:
        print(f"❌ GITHUB HATASI: {e}")

def test_notion():
    print("------------------------------------------------")
    print("2. Notion Bağlantısı Test Ediliyor...")
    try:
        token = os.getenv("NOTION_TOKEN")
        page_id = os.getenv("NOTION_PAGE_ID")
        
        notion = Client(auth=token)
        
        # Sayfaya "Merhaba" yazısı
        notion.blocks.children.append(
            block_id=page_id,
            children=[
                {
                    "object": "block",
                    "type": "paragraph",
                    "paragraph": {
                        "rich_text": [
                            {"type": "text", "text": {"content": "🤖 Merhaba! Bağlantı başarılı (Python Agent Test)"}}
                        ]
                    }
                }
            ]
        )
        print("✅ BAŞARILI! Notion sayfana bir test mesajı yazıldı.")
    except Exception as e:
        print(f"❌ NOTION HATASI: {e}")
    print("------------------------------------------------")

if __name__ == "__main__":
    test_github()
    test_notion()