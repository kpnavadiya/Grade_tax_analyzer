#!/bin/bash

# Automated Git add, commit, and push script

# Add all changes
git add .

# Commit with message passed as argument or default message
msg=${1:-"Update project"}

git commit -m "$msg"

# Push to main branch
git push origin main
