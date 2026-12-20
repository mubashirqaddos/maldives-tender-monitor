# Maldives Tender Monitor

A production automation system built for Ethera Business LLC to monitor tender opportunities across Maldives sources every day.

Live case study: https://mubashirqaddos.vercel.app/work/maldives-tender-monitor/

## Problem

Tender notices were spread across multiple websites. Checking them manually every day was slow, easy to miss, and hard to share with subscribers in a clean format.

## System

- Python scrapers collect notices from 10 sources
- AI categorisation labels each tender by type
- Duplicate detection prevents the same notice being sent twice
- Google Sheets pipeline keeps records review ready
- User and admin dashboards show current opportunities
- Subscriber email alerts send new matching tenders

## Architecture

```text
10 tender sources
  -> scheduled Python scrapers
  -> normalisation and duplicate detection
  -> AI categorisation
  -> Sheets pipeline and dashboards
  -> subscriber email alerts
```

## This repository

Client code, credentials, subscriber data and private source configuration are not included. `demo/` contains a small synthetic example of the deduplication and categorisation logic, with tests, so the engineering approach can be reviewed safely.

## Run the demo

```bash
python -m unittest discover -s demo -p "test_*.py"
```

## Built by

Mubashir Qaddos, AI Automation Engineer and AI Agents Developer.
Portfolio: https://mubashirqaddos.vercel.app
