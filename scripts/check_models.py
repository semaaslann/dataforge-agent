import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("❌ HATA: .env dosyasında GEMINI_API_KEY bulunamadı!")
else:
    print(f"🔑 API Key bulundu: {api_key[:5]}... (Bağlanılıyor)")
    
    try:
        genai.configure(api_key=api_key)
        
        print("\n🔎 Senin Anahtarının Erişebildiği Modeller:")
        print("-" * 40)
        
        # Modelleri listele
        for m in genai.list_models():
            # Sadece içerik üretebilen (generateContent) modelleri göster
            if 'generateContent' in m.supported_generation_methods:
                print(f"👉 {m.name}")
                
        print("-" * 40)
        print("Lütfen bu listeyi kopyalayıp bana at.")

    except Exception as e:
        print(f"❌ BAĞLANTI HATASI: {e}")