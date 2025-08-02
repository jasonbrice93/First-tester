# AI Income Generating Idea Machine

## About

This project is a fully autonomous AI-powered income generating idea machine. It's designed to generate business ideas based on current trends and news from the web. The "AI" is a simple but effective logic that can create structured ideas that can be a starting point for a new venture.

## How it Works

The idea machine works in three steps:

1.  **Inspiration:** The script fetches the latest headlines from Hacker News to get a sense of current trends and topics of interest in the tech community.
2.  **Idea Generation:** Based on a randomly selected headline, the script generates a structured business idea. The idea includes a name, the core problem it solves, a proposed solution, the target audience, a monetization strategy, and a list of initial steps to get started.
3.  **Saving:** The generated idea is saved in a human-readable markdown file, `generated_ideas.md`. The script appends new ideas to this file, creating a log of all generated ideas.

## Usage

To run the idea machine, you need to have Python and `pip` installed.

1.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
2.  **Run the script:**
    ```bash
    python idea_generator.py
    ```
After running the script, a new business idea will be appended to the `generated_ideas.md` file.
