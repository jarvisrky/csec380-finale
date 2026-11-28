##### FINAL - Part 1 #####
##### CSEC-380/480 - Dylan Jarvis ####


'''
1) 10 Points: GitHub API. See PDF for Instructions.
'''

import os
import requests

# Token is read from the GITHUB_TOKEN environment variable so it never ends up in the submission.
#   PowerShell:  $env:GITHUB_TOKEN = "ghp_xxx"
#   Bash:        export GITHUB_TOKEN=ghp_xxx
github_api_url = "https://api.github.com"
auth_token = os.environ.get("GITHUB_TOKEN", "")
headers = {
    "Authorization": f"Bearer {auth_token}",
    "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2022-11-28",
}

def list_repos(username):
    """Fetch repositories for a specific user"""
    url = f"{github_api_url}/users/{username}/repos"
    response = requests.get(url, headers=headers, params={"per_page": 100})

    if response.status_code == 200:
        for repo in response.json():
            print(f"Repo: {repo['name']}")
            print(f"Description: {repo['description']}")
    else:
        print(f"Failed to fetch repositories. Status code: {response.status_code}")

def create_issue(repo, title, body):
    """Create GitHub Issue for specific repo"""
    url = f"{github_api_url}/repos/{repo}/issues"
    data = {"title": title, "body": body}
    response = requests.post(url, headers=headers, json=data)

    if response.status_code == 201:
        print(f"Issue created: {response.json()['html_url']}")
    else:
        print(f"Issue creation Error: {response.status_code} - {response.json()}")

def add_comment(repo, issue_number, comment):
    """Add a comment to an existing issue."""
    url = f"{github_api_url}/repos/{repo}/issues/{issue_number}/comments"
    data = {"body": comment}
    response = requests.post(url, headers=headers, json=data)

    if response.status_code == 201:
        print(f"Comment added: {response.json()['html_url']}")
    else:
        print(f"Comment Error: {response.status_code} - {response.json()}")

# Replace YOUR_GITHUB_USERNAME / YOUR_REPO with your own before running
list_repos("YOUR_GITHUB_USERNAME")
create_issue("YOUR_GITHUB_USERNAME/YOUR_REPO", "New Issue", "This is a New issue.")
add_comment("YOUR_GITHUB_USERNAME/YOUR_REPO", 1, "This is a sample comment")  # Issue number is whatever issue you want to add a comment to
