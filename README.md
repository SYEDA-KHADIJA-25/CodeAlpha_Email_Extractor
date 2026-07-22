# Email Address Extractor

Automates a repetitive task: scans a `.txt` file and pulls out every email address it
contains, built for the CodeAlpha Python Programming Internship (Task 3).

## How to Run
```
python email_extractor.py
```
You will be prompted for a source `.txt` file and an output file name
(defaults to `extracted_emails.txt`).

## Features
- Regex-based email detection
- Removes duplicates (case-insensitive) and sorts the results
- Saves the clean list to a new text file
- Handles a missing input file without crashing

## Concepts Used
`re` (regular expressions), `os`, file handling

## Note
The brief offers three automation ideas (move files, extract emails, scrape a page
title). This solves the email-extraction option since regex-based text parsing is
directly relevant to forensics and log-analysis work. Say the word if you would
rather have the file-mover or web-scraper version instead.
