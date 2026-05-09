# AI Domain Checker

Fast bulk domain availability checker using Python.

Checks domain availability from a domain list and saves available domains into a TXT file.

---

## Features

* Bulk domain checking
* Fast multi-thread support
* TXT export
* Lightweight
* Beginner friendly
* Kali Linux compatible

---

## Installation

Install dependencies:

```bash
pip3 install python-whois
```

---

## Usage

Add domains into:

```text
domains.txt
```

Example:

```text
google123test.com
futurebrandx.com
mynewstartuphub.com
```

Run checker:

```bash
python3 checker.py
```

---

## Output

Available domains are automatically saved into:

```text
available_domains_TIMESTAMP.txt
```

---

## Example Output

```text
[AVAILABLE] futurebrandx.com
[TAKEN] google.com
```

---

## Files

```text
checker.py
domains.txt
requirements.txt
```

---

## Disclaimer

This tool is for educational and research purposes only.

---

## Author

MOHMMAD AAQIB
