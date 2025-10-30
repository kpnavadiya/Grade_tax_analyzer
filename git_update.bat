@echo off
REM Automated Git add, commit, and push

git add .

REM Use first argument as commit message or default message
IF "%1"=="" (
  SET msg=Update project
) ELSE (
  SET msg=%*
)

git commit -m "%msg%"
git push origin main
