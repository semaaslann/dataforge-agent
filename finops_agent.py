import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def get_cost_estimation(tech_stack_description):
    """
    It takes the technologies specified by the architect and calculates the monthly cloud cost.
    """
    model = genai.GenerativeModel('gemini-2.0-flash')

    prompt = f"""
    You are a FinOps Cloud Cost Expert.
    
    INPUT: The Technical Architect has designed a system with this description:
    "{tech_stack_description}"
    
    TASK: Estimate the monthly cost to run this infrastructure on Cloud (AWS/GCP/Huawei).
    
    CRITICAL RULE: Keep the report CONCISE. Maximum 1500 characters.
    Do not write long paragraphs. Use bullet points.
    
    OUTPUT: A professional markdown summary.
    Example:
    "**Estimated Monthly Cost: ~$120**
    * **RDS:** $60 (db.t3.medium)
    * **Compute:** $40 (2x t3.micro)
    * **Storage:** $20 (S3 Standard)"
    """

    try:
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return "Cost estimation could not be generated."