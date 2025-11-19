#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import re

def check_links(text):
    links = re.findall(r'https?://[^\s\u2028\u2029]+', text)
    flagged = []

    for link in links:
        domain = link.split("/")[2]

        if "." not in domain:
            flagged.append(link)

        if domain.endswith((".ru", ".cn", ".xyz")):
            flagged.append(link)

        if "@" in domain:
            flagged.append(link)

    return links, flagged


def check_keywords(text):
    keywords = [
        "verify your account",
        "password",
        "urgent",
        "update your info",
        "login now",
        "confirm",
        "reset",
        "bank",
        "security alert",
        "suspended"
    ]

    hits = []
    lower_text = text.lower()

    for k in keywords:
        if k in lower_text:
            hits.append(k)

    return hits


def phishing_score(links, bad_links, keyword_hits):
    score = 0
    score += len(bad_links) * 2
    score += len(keyword_hits) * 1

    if score >= 5:
        return "High Risk"
    elif score >= 2:
        return "Medium Risk"
    else:
        return "Low Risk"


def analyze_email(text):
    text = text.replace("\u2028", "\n").replace("\u2029", "\n")

    links, bad_links = check_links(text)
    keyword_hits = check_keywords(text)
    risk = phishing_score(links, bad_links, keyword_hits)

    print("Links found:", links)
    print("Suspicious links:", bad_links)
    print("Keyword hits:", keyword_hits)
    print("Risk level:", risk)


# READ FROM FILE ONLY
with open("email.txt", "r", encoding="utf-8") as f:
    email_text = f.read()

analyze_email(email_text)

