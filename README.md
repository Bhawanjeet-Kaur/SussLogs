
# SentinelLog – Linux Security Log Analyzer

SentinelLog is a Python-based security log analysis project designed to collect, parse, and analyze Linux authentication logs to identify potentially suspicious login activity.

## Project Goals

- Collect Linux authentication log entries.
- Parse raw logs into structured security events.
- Identify failed authentication attempts.
- Detect repeated login failures and suspicious patterns.
- Store security events and alerts in SQLite.
- Display security activity through a web dashboard.

## Technology Stack

- Python
- Linux
- Regular Expressions
- SQLite
- Flask
- HTML, CSS and JavaScript
- Chart.js
- Git and GitHub

## Project Structure

```text
SentinelLog/
├── src/
│   └── collector/
│       └── log_collector.py
├── sample_logs/
├── tests/
├── reports/
├── dashboard/
├── .gitignore
├── requirements.txt
└── README.md
```

## Current Progress

- [x] Git repository initialized.
- [x] Linux authentication log collector implemented.
- [ ] Authentication log parser.
- [ ] Security event classification.
- [ ] Failed login detection.
- [ ] SQLite database integration.
- [ ] Flask dashboard.
- [ ] Automated tests.

## Running the Project

Activate your virtual environment:

```bash
source venv/bin/activate
```

Run the log collector:

```bash
python src/collector/log_collector.py
```

## Security and Privacy

Real authentication logs may contain usernames, IP addresses, hostnames, and other sensitive information.

Local log files are excluded from version control. Only sanitized sample data should be published in this repository.

## Project Status

Currently under development.
