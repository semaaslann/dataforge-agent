#  DataForge Agent: The Autonomous Data Engineering Architect

> **Submission for Google AI Agents Intensive - Enterprise Track**

DataForge is an AI-powered Multi-Agent System designed to automate the kickoff phase of Data Engineering projects. It acts as a **Solutions Architect**, **DevOps Engineer**, and **FinOps Analyst** simultaneously to deliver production-ready infrastructure in seconds.

---

##  Key Features

### 1.  Multi-Agent Orchestration (Sequential Flow)
DataForge uses a sequential chain of **2 specialized AI agents** powered by Google Gemini 2.0 Flash:

* **Agent 1: The Architect & DevOps Engineer:**
    * Analyzes the user's idea and dataset schema.
    * Selects the optimal tech stack (e.g., Huawei LTS & MRS vs. AWS Kinesis).
    * Designs the system architecture diagram (Mermaid.js).
    * Writes valid **Infrastructure-as-Code** (`docker-compose.yml`) for deployment.
* **Agent 2: The FinOps Expert:**
    * Waits for the architecture design.
    * Estimates the monthly **Cloud Cost** (AWS/GCP/Huawei Cloud) to prevent budget surprises.

### 2.  Infrastructure as Code (IaC)
It doesn't just give advice; it writes code. The agent automatically creates a **GitHub Repository** populated with:
* Ready-to-run `docker-compose.yml`.
* Standard folder structure (`dags/`, `scripts/`, `sql/`).
* A professional `README.md` for the generated project.

### 3.  Project Management Integration
It acts as a Project Manager by connecting to **Notion**. It automatically:
* Creates a project page.
* Lists detailed engineering tasks as checkboxes.
* Adds the FinOps Budget Report to the project dashboard.

### 4.  Multi-Cloud & Scale Support
DataForge is cloud-agnostic. Users can configure the **Target Cloud** (AWS, Huawei Cloud, Azure) and **Project Scale** (MVP vs Enterprise) via the sidebar.

---

## 🎥 Demo
https://youtu.be/IHhbjTJBRW0

##  Architecture Flow

```mermaid
graph LR
    User["User Input / CSV"] --> App["Streamlit App"]
    App --> Agent1[" Agent 1: Architect & DevOps"]
    Agent1 --> Plan["JSON Plan, Docker Code & Diagram"]
    Plan --> Agent2[" Agent 2: FinOps Expert"]
    Agent2 --> Cost["Cost Report"]
    Cost --> Deploy[" Deployment Manager"]
    Deploy --> GitHub["GitHub Repo (Code + Docs)"]
    Deploy --> Notion["Notion Page (Tasks + Budget)"]

