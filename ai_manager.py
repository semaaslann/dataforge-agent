import os
import json
import re
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def get_project_plan(user_idea, data_preview=None):
    model = genai.GenerativeModel('gemini-2.0-flash') 

    data_context = ""
    if data_preview:
        data_context = f"USER DATASET PREVIEW:\n{data_preview}"

    prompt = f"""
    You are a Senior Data Engineer & Solutions Architect.
    
    User Idea: "{user_idea}"
    {data_context}

    ROLES:
    1. ARCHITECT: Design the system & Mermaid.js diagram.
    2. DEVOPS: Generate 'docker-compose.yml'.
    3. MENTOR: Explain tool choices.

    IMPORTANT: ALWAYS reply in ENGLISH.
    
    OUTPUT JSON FORMAT:
    {{
        "project_name": "Project Name",
        "repo_name": "kebab-case-repo-name",
        "description": "Short description.",
        "educational_note": "Why you chose these tools?",
        "architecture_diagram": "graph LR; A[Source] --> B[Tool]; ...", 
        "docker_compose_content": "version: '3'\\nservices:\\n...", 
        "readme_content": "# Project Name\\n\\n## Description\\n...\\n\\n## Architecture\\n...\\n\\n## Setup\\nRun `docker-compose up -d`...",
        "tasks": ["Task 1", "Task 2"]
    }}
    
    CRITICAL RULES:
    1. Double-escape all backslashes in JSON strings.
    2. NEGATIVE PROMPT FOR README: Do NOT include 'Cost Estimation' in readme_content.
    3. MERMAID DIAGRAM RULE: Always enclose node labels in double quotes! 
       WRONG: A[Log Service (LTS)] 
       RIGHT: A["Log Service (LTS)"]
    """

    safety_settings = [
        {"category": "HARM_CATEGORY_HARASSMENT", "threshold": "BLOCK_NONE"},
        {"category": "HARM_CATEGORY_HATE_SPEECH", "threshold": "BLOCK_NONE"},
        {"category": "HARM_CATEGORY_SEXUALLY_EXPLICIT", "threshold": "BLOCK_NONE"},
        {"category": "HARM_CATEGORY_DANGEROUS_CONTENT", "threshold": "BLOCK_NONE"},
    ]

    try:
        response = model.generate_content(prompt, safety_settings=safety_settings)
        text = response.text.strip()
        
        if text.startswith("```"):
            start = text.find("{")
            end = text.rfind("}") + 1
            if start != -1 and end != 0:
                text = text[start:end]

        try:
            return json.loads(text)
        except json.JSONDecodeError:
            print("⚠️ JSON Fix applied...")
            text = re.sub(r'\\(?![/u"\\bfnrt])', r'\\\\', text)
            return json.loads(text)

    except Exception as e:
        print(f"❌ Architect Error: {e}")
        return None