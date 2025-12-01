import streamlit as st
import pandas as pd
import time
import random
from ai_manager import get_project_plan          # Agent 1 (Architect)
from finops_agent import get_cost_estimation     # Agent 2 (FinOps)
from tools.github_ops import create_github_repo
from tools.notion_ops import create_notion_page


st.set_page_config(page_title="DataForge Agent", page_icon="🛠️", layout="wide")


with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/9626/9626620.png", width=60)
    st.header("⚙️ Configuration")
    
    st.markdown("Customize your architecture:")
    
    # Hedef Bulut Seçimi
    cloud_provider = st.selectbox(
        "Target Cloud Provider",
        ("Huawei Cloud", "AWS", "Google Cloud", "Azure")
    )
    
    # Proje Büyüklüğü Seçimi
    project_scale = st.select_slider(
        "Project Scale",
        options=["MVP (Fast)", "Startup (Scalable)", "Enterprise (High Availability)"]
    )
    
    st.info(f"Agents will design for **{cloud_provider}** at **{project_scale}** scale.")
    st.divider()
    st.caption("Developed by Semanur Aslan\nGoogle AI Agents Intensive")


st.title("DataForge Agent 🛠️")
st.caption(f"Multi-Agent System: Architect -> FinOps -> DevOps | Targeting: {cloud_provider}")


with st.form("project_form"):
    user_idea = st.text_area(
        "Describe your data goal:", 
        height=80,
        placeholder="e.g. Real-time Log Analysis Pipeline with Anomaly Detection."
    )
    uploaded_file = st.file_uploader("Upload CSV sample (Optional - AI analyzes schema)", type=["csv"])
    submitted = st.form_submit_button(" Start Swarm")


if submitted and user_idea:
    
   
    data_preview = None
    if uploaded_file:
        try:
            df = pd.read_csv(uploaded_file)
            data_preview = df.head(3).to_markdown(index=False)
            st.success(f"✅ Data Schema Analyzed: {len(df.columns)} columns detected.")
        except Exception as e:
            st.warning("Could not process CSV file.")

   
    with st.status(f" Agents are working on **{cloud_provider}** architecture...", expanded=True) as status:
        
        
        st.write("🏗️ Designing Architecture, Diagram & Docker environment...")
        
        
        enhanced_idea = f"{user_idea}. Target Cloud Provider: {cloud_provider}. Project Scale: {project_scale}."
        
        plan = get_project_plan(enhanced_idea, data_preview)
        
        if not plan:
            status.update(label="❌ Planning Failed!", state="error")
            st.error("Planning failed. Please try again.")
            st.stop()
            
        st.write(f"✅ Blueprint designed: **{plan['project_name']}**")
        
        # AGENT 2: FINOPS 
        st.write("💸 Handoff to Agent 2 (FinOps)... Estimating Costs...")
        cost_report = get_cost_estimation(plan['description']) 
        st.info(f"Cost Estimation Complete.")
        
       
        try:
            st.markdown(f"```mermaid\n{plan.get('architecture_diagram')}\n```")
        except:
            st.warning("Diagram could not be rendered.")

        # DEPLOYMENT (GitHub & Notion) 
        st.write(" Deploying to GitHub & Notion...")
        
        # README
        final_readme = plan.get('readme_content', '# Project')
        
        unique_suffix = random.randint(1000, 9999)
        final_repo_name = f"{plan['repo_name']}-{unique_suffix}"
        
        
        gh_res = create_github_repo(
            final_repo_name, 
            plan['description'],
            readme_content=final_readme, 
            docker_content=plan.get('docker_compose_content')
        )
        
        
        notion_res = create_notion_page(
            plan['project_name'], 
            plan['tasks'], 
            cost_report=cost_report
        )
        
        status.update(label="🎉 All Agents Finished Successfully!", state="complete", expanded=False)

    
    st.divider()
    
    col1, col2 = st.columns(2)
    with col1:
        if gh_res.get('status') == 'success': 
            st.link_button("📂 Open GitHub Repo (IaC Ready)", gh_res['url'])
        else:
            st.error(f"GitHub Error: {gh_res.get('message')}")
            
    with col2:
        if notion_res.get('status') == 'success': 
            st.link_button("📝 Open Notion Plan (Tasks + Budget)", notion_res['url'])
        else:
            st.error(f"Notion Error: {notion_res.get('message')}")
            
    # --- DETAYLAR ---
    with st.expander("🔍 See FinOps Cost Report"):
        st.markdown(cost_report)
        
    with st.expander("🎓 See Mentor Notes (Why this stack?)"):
        st.info(plan.get('educational_note', 'No notes provided.'))