import os
from notion_client import Client
from dotenv import load_dotenv

load_dotenv()

def create_notion_page(project_name, tasks_list, cost_report=None):
    token = os.getenv("NOTION_TOKEN")
    parent_page_id = os.getenv("NOTION_PAGE_ID")
    
    if not token: return {"status": "error", "message": "Token yok"}

    try:
        notion = Client(auth=token)
        my_blocks = []
        
        my_blocks.append({
            "object": "block", "type": "heading_2",
            "heading_2": {"rich_text": [{"type": "text", "text": {"content": f"🚀 {project_name}"}}]}
        })

        if cost_report:
            # Limiti 1900
            safe_report = cost_report[:1900] + "\n...(Devamı kesildi)" if len(cost_report) > 1900 else cost_report
            
            my_blocks.append({
                "object": "block", "type": "callout",
                "callout": {
                    "rich_text": [{"type": "text", "text": {"content": f"💰 FinOps Report:\n{safe_report}"}}],
                    "icon": {"emoji": "💸"},
                    "color": "gray_background"
                }
            })

        my_blocks.append({
            "object": "block", "type": "heading_3",
            "heading_3": {"rich_text": [{"type": "text", "text": {"content": "📋 Engineering Tasks"}}]}
        })

        for t in tasks_list:
            my_blocks.append({
                "object": "block", "type": "to_do",
                "to_do": {"rich_text": [{"type": "text", "text": {"content": str(t)}}], "checked": False}
            })

        new_page = notion.pages.create(
            parent={"page_id": parent_page_id},
            properties={"title": {"title": [{"text": {"content": project_name}}]}},
            children=my_blocks
        )
        return {"status": "success", "url": new_page["url"]}

    except Exception as e:
        print(f"❌ NOTION CREATE ERROR: {str(e)}")
        return {"status": "error", "message": str(e)}