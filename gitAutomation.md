## Git Automation Scripts

This project includes automation scripts to simplify common Git operations (add, commit, push) with a single command.

# Available Scripts
git_update.sh — For Linux/macOS users

git_update.bat — For Windows users

## Usage Instructions

Open your terminal (Git Bash or shell on Linux/macOS, Command Prompt on Windows).

Navigate to the project root directory, e.g.,

# bash
cd /path/to/Grade_tax_analyzer

Run the script with a commit message argument:

On Linux/macOS:

# bash
./git_update.sh "Your commit message here"
(Make sure the script is executable with chmod +x git_update.sh)

On Windows:

# text
git_update.bat Your commit message here

If no message is provided, the default message "Update project" will be used.