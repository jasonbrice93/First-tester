import requests
from bs4 import BeautifulSoup
import json
import random
import datetime

def get_inspiration():
    """
    Fetches inspirational content from Hacker News.
    """
    try:
        response = requests.get("https://news.ycombinator.com")
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")
        titles = [a.text for a in soup.find_all("a")]
        # The titles are in the format "1. ...", "2. ...", etc.
        # and there are other links as well. A better way is to find the 'titleline' class
        title_elements = soup.select('.titleline > a')
        if not title_elements:
            # Fallback for plain text parsing
            titles = [line for line in response.text.split('\n') if 'points by' in line]
            if titles:
                return random.choice(titles).strip()
            return None

        titles = [el.text for el in title_elements]
        return random.choice(titles)
    except requests.exceptions.RequestException as e:
        print(f"Error fetching inspiration: {e}")
        return None

def generate_idea(title):
    """
    Generates a structured business idea based on a given title.
    """
    # Simple "AI" to generate idea parts based on the title
    idea_name = f"{title.split()[0]} as a Service"
    core_problem = f"The difficulty of managing '{title}' for small to medium businesses."
    solution = f"A subscription-based web platform that simplifies '{title}' using AI-powered automation and a user-friendly interface."
    target_audience = "Small to medium-sized businesses, startups, and individual entrepreneurs."
    monetization_strategy = "Monthly subscription tiers (Basic, Pro, Enterprise) based on usage and features."
    initial_steps = [
        "1. Conduct market research to validate the problem and identify the target audience's key pain points.",
        "2. Develop a Minimum Viable Product (MVP) with core features.",
        "3. Launch a beta program with a small group of users to gather feedback.",
        "4. Iterate on the product based on feedback and prepare for a public launch."
    ]

    return {
        "name": idea_name,
        "problem": core_problem,
        "solution": solution,
        "target_audience": target_audience,
        "monetization": monetization_strategy,
        "initial_steps": initial_steps
    }

def save_idea(idea):
    """
    Saves the generated idea to a markdown file.
    """
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("generated_ideas.md", "a") as f:
        f.write(f"## Idea Generated on {timestamp}\n\n")
        f.write(f"### {idea['name']}\n\n")
        f.write(f"**Core Problem:** {idea['problem']}\n\n")
        f.write(f"**Solution:** {idea['solution']}\n\n")
        f.write(f"**Target Audience:** {idea['target_audience']}\n\n")
        f.write(f"**Monetization Strategy:** {idea['monetization']}\n\n")
        f.write("**Initial Steps:**\n")
        for step in idea['initial_steps']:
            f.write(f"- {step}\n")
        f.write("\n---\n\n")

if __name__ == "__main__":
    inspiration = get_inspiration()
    if inspiration:
        idea = generate_idea(inspiration)
        save_idea(idea)
        print("New business idea generated and saved!")
    else:
        print("Could not get inspiration. No idea generated.")
