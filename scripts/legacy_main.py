import time
import random
from ai_manager import get_project_plan
from tools.github_ops import create_github_repo
from tools.notion_ops import create_notion_page

def main():
    print("\n" + "="*50)
    print("🤖 DEV-START AGENT - ENTERPRISE EDITION")
    print("="*50)
    
    # 1. Kullanıcıdan fikri al
    user_input = input("\n💡 Describe your project idea: ")
    
    if not user_input:
        print("❌ No input provided. Exiting.")
        return

    # 2. Beyni çalıştır (Planlama)
    print("\n🧠 Agent is analyzing requirements...")
    plan = get_project_plan(user_input)
    
    if not plan:
        print("❌ Failed to generate a plan. Please try again.")
        return

    print(f"\n📋 PLAN GENERATED: {plan['project_name']}")
    
    # Benzersiz isim oluşturma
    unique_suffix = random.randint(1000, 9999)
    final_repo_name = f"{plan['repo_name']}-{unique_suffix}"
    print(f"   Final Repo Name: {final_repo_name}")
    print(f"   Tasks Count: {len(plan['tasks'])}")

    # 3. GitHub Ajanını Çalıştır
    print("\nOctocat is working on GitHub... 🐙")
    github_result = create_github_repo(final_repo_name, plan['description'])
    
    # --- DEBUG SATIRI: Gelen cevabı görelim ---
    # print(f"DEBUG GITHUB: {github_result}") 
    
    # status kontrolünü 'get' ile yapalım ki hata varsa çökmeyelim
    if github_result.get('status') == 'success':
        print(f"✅ GitHub Repo Created: {github_result.get('url')}")
    else:
        # Eğer 'message' yoksa 'Bilinmeyen Hata' yazsın, çökmesin.
        error_msg = github_result.get('message', 'Bilinmeyen Hata (Detay yok)')
        print(f"❌ GitHub Error: {error_msg}")
        print(f"   Tam Yanıt: {github_result}") # Hatanın ne olduğunu görelim

    # 4. Notion Ajanını Çalıştır
    print("\nWriting tasks to Notion... 📝")
    notion_result = create_notion_page(plan['project_name'], plan['tasks'])
    
    
    if notion_result.get('status') == 'success':
        print(f"✅ Notion Page Created: {notion_result.get('url')}")
    else:
        error_msg = notion_result.get('message', 'Bilinmeyen Hata')
        print(f"❌ Notion Error: {error_msg}")

    print("\n" + "="*50)
    print("🎉 MISSION ACCOMPLISHED! READY TO CODE.")
    print("="*50 + "\n")

if __name__ == "__main__":
    main()