import os
from github import Github
from dotenv import load_dotenv

load_dotenv()


def create_github_repo(repo_name, description, readme_content=None, docker_content=None):
    token = os.getenv("GITHUB_TOKEN")
    if not token:
        return {"status": "error", "message": "GitHub Token yok!"}

    try:
        g = Github(token)
        user = g.get_user()
        
        # 1. Create Repo
        repo = user.create_repo(repo_name, description=description, auto_init=True)
        
        # 2. Update README
        if readme_content:
            try:
                # Find README and update
                contents = repo.get_contents("README.md")
                repo.update_file("README.md", "Update Docs by FinOps Agent", readme_content, contents.sha)
            except:
                # create
                repo.create_file("README.md", "Init Docs", readme_content)

        # 3. Add Docker Compose File (Varsa)
        if docker_content:
            repo.create_file("docker-compose.yml", "Init Infrastructure", docker_content)
        
        # 4. Standart Folder
        repo.create_file("scripts/.gitkeep", "Init Scripts", "")
        repo.create_file("sql/.gitkeep", "Init SQL", "")

        return {"status": "success", "url": repo.html_url}
        
    except Exception as e:
        return {"status": "error", "message": str(e)}