import requests
from datetime import datetime


# ============================================
# DECORATOR FOR LOGGING
# ============================================
def log_action(func):
    """
    Decorator that logs when a function starts and ends.
    Decorators wrap around functions to add extra behavior.
    """
    def wrapper(*args, **kwargs):
        # Get current time
        time_now = datetime.now().strftime("%H:%M:%S")
        print(f"[{time_now}] Starting: {func.__name__}...")
        
        # Call the original function
        result = func(*args, **kwargs)
        
        # Log completion
        time_now = datetime.now().strftime("%H:%M:%S")
        print(f"[{time_now}] Finished: {func.__name__}")
        
        return result
    return wrapper


# ============================================
# GITHUB ANALYZER CLASS
# ============================================
class GitHubAnalyzer:
    """
    A class to analyze GitHub user profiles.
    
    OOP Concepts used:
    - __init__: Constructor to set up the object
    - self: Refers to the current object
    - Methods: Functions that belong to the class
    """
    
    def __init__(self, username):
        """Set up the analyzer with a username."""
        self.username = username
        self.user_data = None
        self.repos = None
        
        # Headers to tell GitHub what format we want
        self.headers = {
            "Accept": "application/vnd.github.v3+json"
        }
    
    @log_action
    def fetch_user(self):
        """
        Fetch user info from GitHub API.
        
        Uses:
        - requests.get() to make HTTP request
        - headers to specify response format
        - .json() to parse JSON response into Python dict
        """
        url = f"https://api.github.com/users/{self.username}"
        
        # Make request with headers
        response = requests.get(url, headers=self.headers)
        
        # Check if user exists
        if response.status_code == 404:
            print(f"❌ User '{self.username}' not found!")
            return False
        
        # Parse JSON response into Python dictionary
        self.user_data = response.json()
        return True
    
    @log_action
    def fetch_repos(self):
        """
        Fetch all repositories for the user.
        
        JSON parsing: .json() converts JSON text into Python list
        """
        url = f"https://api.github.com/users/{self.username}/repos"
        
        response = requests.get(url, headers=self.headers)
        
        # Parse JSON into Python list of dictionaries
        self.repos = response.json()
    
    def get_stats(self):
        """Calculate repository statistics."""
        total_stars = 0
        total_forks = 0
        most_starred_repo = None
        most_stars = 0
        
        for repo in self.repos:
            total_stars += repo['stargazers_count']
            total_forks += repo['forks_count']
            
            if repo['stargazers_count'] > most_stars:
                most_stars = repo['stargazers_count']
                most_starred_repo = repo['name']
        
        return {
            'total_stars': total_stars,
            'total_forks': total_forks,
            'most_starred_repo': most_starred_repo,
            'most_stars': most_stars
        }
    
    def show_report(self):
        """Display the complete analysis report."""
        print("\n" + "="*60)
        print(f"GitHub User Analysis: @{self.username}")
        print("="*60 + "\n")
        
        # Fetch user info (uses decorator for logging)
        if not self.fetch_user():
            return
        
        # Display profile info from parsed JSON
        print("\n📊 Profile Information:")
        print(f"   Name: {self.user_data.get('name', 'N/A')}")
        print(f"   Bio: {self.user_data.get('bio', 'N/A')}")
        print(f"   Location: {self.user_data.get('location', 'N/A')}")
        print(f"   Public Repos: {self.user_data['public_repos']}")
        print(f"   Followers: {self.user_data['followers']}")
        print(f"   Following: {self.user_data['following']}")
        
        # Fetch repos (uses decorator for logging)
        self.fetch_repos()
        
        if len(self.repos) == 0:
            print("\n   No public repositories found.")
            return
        
        print(f"\n   Found {len(self.repos)} repositories!")
        
        # Show statistics
        print("\n⭐ Repository Statistics:")
        stats = self.get_stats()
        print(f"   Total Stars: {stats['total_stars']}")
        print(f"   Total Forks: {stats['total_forks']}")
        print(f"   Most Popular Repo: {stats['most_starred_repo']} ({stats['most_stars']} ⭐)")
        
        print("\n" + "="*60 + "\n")


# ============================================
# MAIN PROGRAM
# ============================================
print("GitHub User Analyzer")
print("-" * 40)

username = input("Enter GitHub username: ")

# Create object from class (OOP)
analyzer = GitHubAnalyzer(username)

# Run the analysis
analyzer.show_report()
