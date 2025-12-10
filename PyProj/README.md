# GitHub User Analyzer

A Python tool to analyze GitHub user profiles and their repositories.

## Features

- 📊 Fetches user profile information
- 💻 Analyzes programming languages used
- ⭐ Tracks repository statistics (stars, forks, watchers)
- 📅 Shows repository creation timeline
- 🔍 Identifies most popular repositories

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

Run the analyzer:
```bash
python github_analyzer.py
```

Then enter a GitHub username when prompted.

### Using as a Module

```python
from github_analyzer import GitHubUserAnalyzer

# Basic usage
analyzer = GitHubUserAnalyzer("torvalds")
analyzer.generate_report()

# With GitHub token (for higher rate limits)
analyzer = GitHubUserAnalyzer("torvalds", token="your_github_token")
analyzer.generate_report()

# Get specific data
user_info = analyzer.get_user_info()
repos = analyzer.get_repositories()
languages = analyzer.analyze_languages(repos)
```

## GitHub API Rate Limits

- **Without token**: 60 requests per hour
- **With token**: 5,000 requests per hour

To create a personal access token:
1. Go to GitHub Settings → Developer settings → Personal access tokens
2. Generate new token (classic)
3. No special scopes needed for public data

## Example Output

```
============================================================
GitHub User Analysis: @torvalds
============================================================

📊 Profile Information:
   Name: Linus Torvalds
   Bio: N/A
   Company: N/A
   Location: Portland, OR
   Public Repos: 6
   Followers: 200000
   Following: 0
   Account Created: 2011-09-03

💻 Programming Languages:
   C: 3 repos
   Python: 2 repos
   Shell: 1 repos

⭐ Repository Statistics:
   Total Stars: 180000
   Total Forks: 52000
   Most Starred Repo: linux (175000 ⭐)

📅 Repositories Created by Year:
   2023: 1 repos
   2020: 2 repos
   2011: 3 repos
============================================================
```

## License

MIT
