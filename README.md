# URL Status Checker

This project is a simple Python script that checks whether websites are reachable or not.

Instead of manually opening websites in a browser, this script reads URLs from a file and checks their HTTP status automatically.

## What this script does
- Reads website URLs from a text file
- Checks if a site is UP or DOWN
- Displays HTTP status codes with simple meaning
- Gives a final summary of reachable and unreachable sites

## Why I built this
I wanted to understand how website availability is checked at a basic level.  
This project helped me learn how monitoring tools detect website downtime.

## Example
If a website is working:


If a website is down:


## Security / Real-world use
- Website uptime monitoring  
- Early detection of service outages  
- Useful for SOC / NOC basic checks  

## Environment
- OS: Kali Linux  
- Language: Python 3  

## What I learned
From this project, I learned how HTTP status codes work, how to read input from files, and how basic monitoring logic is implemented using Python.
