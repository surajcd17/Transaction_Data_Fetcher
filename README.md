# Transaction Data Fetcher
A CLI tool to fetch and summarize Bitcoin transaction data using public API.

## Current Status 
### 1. Basics
- **CLI Input**
   - Validates a input Hash Id

## Quickstart
- ### Pre-Requisites
   - Python 3.10+
   - install $\color{red}{\text{requests}}$ module as it doesn't come pre-installed .Use:`pip install requests`

- ### How to run the CLI
1. Change the directory to where the folder 
2. `python app.py --txid <tx_id> ` 
"where <tx_id> is the Transaction id"

## Features

## Roadmap

## Sample Output 

## How it works (under the hood):
1. ### app.py 
-  Takes the input Id and validates it using the "vaildate_hash" function using "argparse" module by stripping the hash function from the command line ,validates it and then returns a validated message. 