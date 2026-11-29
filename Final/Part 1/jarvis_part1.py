##### FINAL - Part 1 #####
##### CSEC-380/480 - Dylan Jarvis ####


'''
1) 10 Points: GitHub API. See PDF for Instructions.
'''

import os
import requests

github_api_url = "https://api.github.com"
auth_token = os.environ.get("GITHUB_TOKEN", "")
headers = {"Authorization": f"Bearer {auth_token}"}

def list_repos(username):
    """Fetch repositories for a specific user"""
    gh_gossip = requests.get(f"{github_api_url}/users/{username}/repos", headers=headers)
    if gh_gossip.status_code == 200:
        for shiny_repo in gh_gossip.json():
            print(f"Repo: {shiny_repo['name']}")
            print(f"Description: {shiny_repo['description']}")
    else:
        print(f"Failed to fetch repositories. Status code: {gh_gossip.status_code}")

def create_issue(repo, title, body):
    """Create GitHub Issue for specific repo"""
    complaint_box = {"title": title, "body": body}
    gh_gossip = requests.post(f"{github_api_url}/repos/{repo}/issues", headers=headers, json=complaint_box)
    if gh_gossip.status_code == 201:
        print(f"Issue created: {gh_gossip.json()['html_url']}")
    else:
        print(f"Issue creation Error: {gh_gossip.status_code} - {gh_gossip.json()}")

def add_comment(repo, issue_number, comment):
    """Add a comment to an existing issue."""
    two_cents = {"body": comment}
    gh_gossip = requests.post(f"{github_api_url}/repos/{repo}/issues/{issue_number}/comments", headers=headers, json=two_cents)
    if gh_gossip.status_code == 201:
        print(f"Comment added: {gh_gossip.json()['html_url']}")
    else:
        print(f"Comment Error: {gh_gossip.status_code} - {gh_gossip.json()}")

list_repos("jarvisrky")
create_issue("jarvisrky/csec380-finale", "New Issue", "This is a New issue.")
add_comment("jarvisrky/csec380-finale", 1, "This is a sample comment")
