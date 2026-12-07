# Mini Project 01 — Security Indicator Checker (IOC Matcher)

## Project Overview

The Security Indicator Checker is a Python-based cybersecurity utility designed to identify potentially malicious indicators in network traffic logs by comparing them against a predefined threat intelligence dataset.

In a typical security monitoring environment, analysts deal with large amounts of network activity and security events. Manually checking every IP address or domain against known threat intelligence sources can become inefficient.

This project demonstrates how Python can automate a basic Indicator of Compromise (IOC) matching workflow.

The application processes network log entries, extracts relevant indicators, checks them against known malicious IP addresses and domains, and generates a structured report identifying suspicious and clean traffic.

## Problem Statement

Security analysts frequently encounter network logs containing IP addresses and domain names that require investigation.

Without automated matching, identifying indicators that appear in a known threat intelligence feed requires repetitive manual checks.

This project addresses that problem by implementing a simple automated IOC matching mechanism using Python data structures and control flow.

## Project Objectives

- Automate indicator extraction from raw network log entries.
- Maintain a predefined threat intelligence dataset.
- Identify known malicious IP addresses and domains.
- Separate detected threats from clean indicators.
- Generate a readable terminal-based security report.
- Demonstrate practical applications of Python in SOC workflows.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Application development |
| Strings | Processing raw network logs |
| Functions | Organizing reusable application logic |
| Dictionaries | Organizing threat intelligence data |
| Sets | Maintaining unique malicious indicators |
| Lists | Storing detected and clean indicators |
| Loops | Processing multiple log entries |
| Conditional Statements | Classifying indicators |
| File Handling | Optional report generation |

No external Python packages are required for the core implementation.

## How It Works

The application follows a straightforward processing workflow.

```text
          Network Traffic Logs
                   |
                   v
          Process Log Entries
                   |
                   v
          Extract Indicators
           (IP / Domain)
                   |
                   v
        Compare Against Threat Intel
                   |
             +-----+-----+
             |           |
             v           v
        Threat Found   No Match
             |           |
             v           v
       Detected List   Clean List
             |           |
             +-----+-----+
                   |
                   v
          Generate SOC Report
                   |
                   v
             Final Output
```

## Threat Intelligence Structure

The project uses a dictionary containing two sets to organize known malicious indicators.

```python
threat_intel = {
    "malicious_ips": {
        "192.168.1.100",
        "45.33.32.156",
        "185.220.101.5"
    },

    "malicious_domains": {
        "malware-drop.com",
        "c2-server.net",
        "phish-bank.org"
    }
}
```

Using sets allows efficient membership testing and prevents duplicate entries within each indicator category.

## Sample Input

The application processes a collection of network traffic log entries.

```python
traffic_logs = [
    "DNS query for google.com",
    "Inbound connection from 185.220.101.5",
    "DNS query for malware-drop.com",
    "Outbound connection to 142.250.190.46",
    "DNS query for c2-server.net",
    "Inbound connection from 192.168.1.50"
]
```

Each entry contains an indicator that needs to be extracted and checked.

## Core Functionality

### 1. Indicator Extraction

The application extracts the final element from each log entry using Python string processing.

```python
indicator = log.split()[-1]
```

### 2. Threat Intelligence Matching

The extracted indicator is checked against the malicious IP and domain sets.

The matching logic determines whether an indicator belongs to either threat intelligence category.

### 3. Indicator Classification

The application maintains separate collections for:

- Detected threats.
- Clean indicators.

A Boolean flag can be used to track whether an indicator has been found in the threat intelligence dataset.

### 4. Report Generation

The results are organized into a readable terminal report.

The report identifies detected indicators and separates them from indicators that did not match the supplied threat intelligence data.

## Expected Output

```text
========== SOC INDICATOR REPORT ==========

[!] THREATS DETECTED (3):
    - 185.220.101.5 (Malicious IP)
    - malware-drop.com (Malicious Domain)
    - c2-server.net (Malicious Domain)

[+] CLEAN TRAFFIC (3):
    - google.com
    - 142.250.190.46
    - 192.168.1.50

==========================================
```

The classification is based only on the supplied threat intelligence dataset. An indicator not found in the dataset is not necessarily safe or trustworthy.

## Implementation Concepts Demonstrated

This project combines several Python fundamentals into one practical application.

| Concept | Implementation |
|---|---|
| String Processing | Extracting indicators from log entries |
| Functions | Encapsulating matching operations |
| Dictionaries | Organizing threat intelligence categories |
| Sets | Efficient indicator membership checks |
| Lists | Maintaining categorized results |
| Loops | Processing multiple log entries |
| Conditional Logic | Determining indicator classifications |
| Boolean Flags | Tracking matching results |
| Debugging | Identifying and correcting implementation errors |
| File Handling | Optional saving of security reports |

## Debugging and Problem-Solving

An important part of developing this project was debugging the initial implementation rather than relying on a ready-made solution.

The development process involved identifying and correcting several programming issues:

- Syntax errors caused by conflicting quotation marks.
- Incorrect collection methods, including using `.append()` on dictionaries.
- Incorrect membership checks against dictionary values.
- Function execution and result-management issues.
- Incorrect use of collection methods for counting.
- Report formatting and indicator classification problems.

One important improvement involved implementing a Boolean flag to track whether an indicator matched any threat intelligence set.

This provided a practical understanding of loop control, conditional logic, and early termination using `break`.

The implementation also highlighted the importance of keeping function results local and returning structured data instead of relying on external global variables.

## Optional Enhancement — Report File Generation

The project can be extended to save detected threats into a text report.

Example:

```python
with open("threat_report.txt", "w") as f:
    f.write("=== IOC DETECTIONS ===\n")
    f.write("Detected indicators will be written here.\n")
```

This introduces a basic file-output workflow that can be expanded in subsequent learning sections.

## Learning Outcomes

Through this project, I applied Python fundamentals to a practical cybersecurity problem.

The main outcomes include:

- Understanding a basic IOC matching workflow.
- Processing unstructured network log entries.
- Using sets for threat intelligence lookups.
- Combining multiple Python data structures.
- Implementing reusable matching logic.
- Debugging syntax, runtime, and logical errors.
- Understanding how automated indicator matching supports SOC operations.

## Future Improvements

Potential extensions include:

- Reading threat intelligence feeds from external files.
- Processing actual Linux authentication and network logs.
- Supporting IP addresses, domains, and file hashes.
- Validating extracted indicators.
- Handling malformed log entries.
- Generating timestamped reports.
- Integrating external threat intelligence APIs.
- Producing structured JSON reports.

These improvements can transform the basic IOC matcher into a more comprehensive security analysis utility.

## Security Disclaimer

This project is an educational implementation of IOC matching. Its threat intelligence data is predefined and illustrative. It does not perform live threat intelligence verification or establish that unmatched indicators are safe.

---

**Project Category:** Cybersecurity Automation / Threat Intelligence

**Focus Area:** Security Operations Center (SOC)

**Implementation Language:** Python 3

**Project Type:** Standalone Mini Project