import subprocess
import sys

def get_staged_diff():
    try:
        # Check if we are in a git repo
        subprocess.run(["git", "rev-parse", "--is-inside-work-tree"], check=True, capture_output=True)
        
        # Get staged changes
        result = subprocess.run(
            ["git", "diff", "--cached"],
            capture_output=True,
            text=True,
            check=True
        )
        return result.stdout
    except subprocess.CalledProcessError:
        return None

def is_repo_clean():
    result = subprocess.run(
        ["git", "diff", "--cached", "--quiet"],
        capture_output=False
    )
    return result.returncode == 0

def commit(message):
    try:
        subprocess.run(["git", "commit", "-m", message], check=True)
        return True
    except subprocess.CalledProcessError:
        return False
