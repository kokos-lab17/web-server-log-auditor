\# Web Server Log Auditor



A Python-based command-line tool that analyzes web server logs, generates traffic and system health statistics, and flags IP addresses with repeated HTTP errors.



\## Features



\- \*\*Log Parsing:\*\* Extracts IP addresses, HTTP methods, endpoints, and response codes from server logs.

\- \*\*Traffic Analysis:\*\* Calculates total requests and unique visitors.

\- \*\*Error Monitoring:\*\* Counts HTTP 4xx and 5xx responses and calculates the error rate.

\- \*\*Endpoint Statistics:\*\* Identifies the three most frequently accessed endpoints.

\- \*\*Security Alerts:\*\* Flags IP addresses that exceed a configurable failed-request threshold.

\- \*\*Input Validation:\*\* Safely ignores malformed log entries.

\- \*\*Unit Testing:\*\* Includes tests for parsing, suspicious IP detection, and traffic metrics.



\## Technologies Used



\- Python 3

\- Regular Expressions (`re`)

\- Collections (`Counter`)

\- Pytest-compatible test functions



\## Getting Started



\### 1. Clone the repository



```bash

git clone https://github.com/YOUR-USERNAME/web-server-log-auditor.git

cd web-server-log-auditor

```



\### 2. Run the project



```bash

python project.py sample\_server.log

```



You can also specify a custom failed-request threshold:



```bash

python project.py sample\_server.log 3

```



The default threshold is 5 failed requests.



\### 3. Run the tests



Install pytest:



```bash

pip install pytest

```



Run:



```bash

pytest -v

```



\## Example Output



The program generates a terminal-based audit report containing:



\- Total valid requests

\- Unique visitor IP addresses

\- HTTP error count and error rate

\- Top three requested endpoints

\- Suspicious IP addresses exceeding the configured threshold



\## Project Structure



```text

web-server-log-auditor/

├── project.py

├── test\_project.py

├── sample\_server.log

├── requirements.txt

├── .gitignore

└── README.md

```



\## Purpose



This project was developed as the final project for Harvard's CS50's Introduction to Programming with Python (CS50P).



It demonstrates Python programming, file handling, regular expressions, data analysis, command-line arguments, and automated testing.



\---



\*\*Author:\*\* Khushi Kataria 

\*\*Course:\*\* Harvard CS50P

