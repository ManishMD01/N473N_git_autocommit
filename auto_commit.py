import subprocess
import time
import os
from datetime import datetime

# 1. Update this to the full path of your local Git repository
REPO_PATH = "/home/ee_2018_mrdhodare/Git/N473N_git_autocommit"
INTERVAL_SECONDS = 100  # 1.5 minutes

# 2. Your Git identity
GIT_USER_NAME = "ManishMD01"
GIT_USER_EMAIL = "manishdhodare123@gmail.com"

def run_git(args):
    return subprocess.run(
        ["git"] + args,
        cwd=REPO_PATH,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        universal_newlines=True
    )

def setup_git_identity():
    run_git(["config", "--local", "user.name", GIT_USER_NAME])
    run_git(["config", "--local", "user.email", GIT_USER_EMAIL])

def sync_changes():
    # Skip if repo doesn't exist or Git is currently locked/busy
    if not os.path.exists(REPO_PATH) or os.path.exists(os.path.join(REPO_PATH, ".git", "index.lock")):
        return

    # Check for any modified, staged, or untracked files
    status = run_git(["status", "--porcelain"]).stdout.strip()
    if not status:
        return

    # Detect the currently checked-out branch
    branch_res = run_git(["rev-parse", "--abbrev-ref", "HEAD"])
    branch = branch_res.stdout.strip()
    if branch_res.returncode != 0 or branch == "HEAD":
        return

    # Stage, commit, and push to the active branch
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    run_git(["add", "."])
    run_git(["commit", "-m", f"Auto-commit: {timestamp}"])
    run_git(["push", "origin", branch])

def main():
    setup_git_identity()
    while True:
        try:
            sync_changes()
        except Exception:
            pass  # Keep running silently if a temporary network error occurs
        time.sleep(INTERVAL_SECONDS)

if __name__ == "__main__":
    main()
