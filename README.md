# Log & Cost Analyzer - Project 2

## Description
Analyze app.log and billing.csv. Find noisy services and over-budget teams.

## Setup
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

## How to run
python3 main.py app.log billing.csv

## Outputs
- Tables in terminal
- report.json
- report.csv

## Files
- parsers.py - read log and CSV files, skip malformed lines
- report.py - count, total and format results
- main.py - command-line entry point (sys.argv)
