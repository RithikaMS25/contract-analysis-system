import re

def extract_entities(text):

    result = {
        "Person": [],
        "Organization": [],
        "Money": [],
        "Date": [],
        "Role": []
    }

    # -------- PERSON --------
    persons = re.findall(r'\b[A-Z][a-z]+ [A-Z][a-z]+\b', text)

    # -------- ORGANIZATION --------
    orgs = re.findall(r'\b[A-Z][A-Za-z]+ (?:Corporation|Corp|Ltd|LLC|Company)\b', text)

    # -------- MONEY --------
    money = re.findall(r'\$\d+(?:,\d{3})*(?:\.\d+)?', text)

    # -------- DATE --------
    dates = re.findall(r'\b\d{1,2} [A-Za-z]+ \d{4}\b', text)

    # -------- ROLE DETECTION (SMART PART) --------
    roles = []

    if "agrees to pay" in text.lower():
        roles.append("Payer")

    if "borrower" in text.lower():
        roles.append("Borrower")

    if "lender" in text.lower():
        roles.append("Lender")

    if "seller" in text.lower():
        roles.append("Seller")

    if "buyer" in text.lower():
        roles.append("Buyer")

    # Remove duplicates
    result["Person"] = list(set(persons))
    result["Organization"] = list(set(orgs))
    result["Money"] = list(set(money))
    result["Date"] = list(set(dates))
    result["Role"] = roles if roles else ["Not identified"]

    return result