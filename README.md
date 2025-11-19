Overview
Scans emails for phishing. Detects links, suspicious domains, and phishing keywords.
Assigns a risk level: Low, Medium, or High.

Features
Detects all URLs in the email.
Flags suspicious domains.
Finds phishing-related keywords.
Calculates risk level.
Reads emails from a text file.

Requirements
Python 3
Works on macOS, Windows, or Linux
No extra libraries needed
Setup
Save the email to a plain text file, e.g., email.txt.
Place the file in the same folder as the script.
Open Terminal and navigate to the folder.

Usage
Run the script with:
python3 emailphishingdetector.py email.txt
Output includes:
Links found – all URLs in the email
Suspicious links – flagged URLs
Keyword hits – phishing keywords detected
Risk level – Low, Medium, or High

How It Works
Links: Detects URLs and flags suspicious domains, including .ru, .cn, .xyz, malformed domains, and links containing @.
Keywords: Searches for common phishing terms like password, verify your account, update your info, and suspended.
Scoring:
2 points per suspicious link
1 point per keyword
Risk levels:
High ≥ 5 points
Medium 2–4 points
Low < 2 points

Example Output
Links found: ['http://secure-login-update-account.com/verify']
Suspicious links: []
Keyword hits: ['password', 'update your info']
Risk level: Medium Risk

Notes
Works with plain text emails.
Hidden Unicode characters are cleaned automatically.
Can be extended to detect more sophisticated phishing patterns.

License
Free for personal and educational use.
