"""9l: phishing triage. Score emails with simple rules, then measure how good your rules are.

Phishing is still the #1 way attackers get in. Mail filters use thousands of signals and machine learning;
you'll build the "rules" version, the same idea that came first and is still inside every filter.

`emails.csv` has 240 emails (made up, for practice): id, from_name, from_address, reply_to, subject,
body, links (space separated URLs) and label ("phish" or "ham", ham = legit). The bad domains use
.example / .test, which are reserved names that can never be real websites.

Then the important part: MEASURE. A filter that flags everything catches 100% of phish and is useless.
  precision = of the emails you flagged, how many were really phish?  (low = you annoy people)
  recall    = of the real phish, how many did you flag?               (low = attacks get through)

Expected output of `python phishing.py`:
    threshold  precision  recall  accuracy
            1      0.632   0.978     0.771
            2      0.735   0.925     0.842
            3      0.923   0.903     0.933
            4      1.000   0.763     0.908
            5      1.000   0.710     0.887
            6      1.000   0.688     0.879
            7      1.000   0.591     0.842
            8      1.000   0.495     0.804
    at threshold 4: 71 phish caught, 22 missed, 0 legit emails wrongly flagged
    example of a missed phish: 'Re: quick favor' from sam86@freemail.example
"""
import csv
import re
from pathlib import Path
from urllib.parse import urlparse

HERE = Path(__file__).parent

BRANDS = {"paypal": "paypal.com", "microsoft": "microsoft.com", "netflix": "netflix.com", "amazon": "amazon.com"}
URGENT_WORDS = ["urgent", "immediately", "suspended", "final notice", "within 24 hours", "action required", "expires"]
CREDENTIAL_WORDS = ["password", "verify", "login", "confirm your identity", "gift card"]
IP_HOST = re.compile(r"^\d{1,3}(\.\d{1,3}){3}$")


def domain_of(address: str) -> str:
    """The part after "@", lowercased. "" if there's no "@"."""
    return address.rpartition("@")[2].lower() if "@" in address else ""


def is_brand_domain(domain: str, brand: str) -> bool:
    """True if domain IS the brand's real domain or a subdomain of it: "paypal.com", "www.paypal.com".
    NOT "paypal.com.evil.test" or "paypal-security.example". Hint: == or .endswith("." + real)"""
    real = BRANDS[brand]
    return domain == real or domain.endswith("." + real)


def reasons(email: dict[str, str]) -> list[tuple[str, int]]:
    """Which rules fire for this email, as a list of (rule, points), in THIS order (each rule at most once):

    ("brand_spoof", 3)  from_name mentions a brand (case-insensitive) but the sender domain isn't that brand's domain
    ("reply_to", 2)     reply_to is not empty and its domain differs from the sender's domain
    ("ip_link", 3)      a link's host (urlparse(url).hostname) is an IP address (IP_HOST)
    ("lookalike", 3)    a link's host contains a brand name but isn't that brand's domain
    ("http_link", 1)    a link starts with "http://" (not encrypted)
    ("urgent", 1)       subject or body (lowercased) contains any URGENT_WORDS
    ("credentials", 2)  subject or body (lowercased) contains any CREDENTIAL_WORDS
    """
    sender = domain_of(email["from_address"])
    links = email["links"].split()
    hosts = [(urlparse(url).hostname or "").lower() for url in links]
    text = (email["subject"] + " " + email["body"]).lower()
    name = email["from_name"].lower()
    found = []
    if any(brand in name and not is_brand_domain(sender, brand) for brand in BRANDS):
        found.append(("brand_spoof", 3))
    if email["reply_to"] and domain_of(email["reply_to"]) != sender:
        found.append(("reply_to", 2))
    if any(IP_HOST.match(host) for host in hosts):
        found.append(("ip_link", 3))
    if any(brand in host and not is_brand_domain(host, brand) for host in hosts for brand in BRANDS):
        found.append(("lookalike", 3))
    if any(url.startswith("http://") for url in links):
        found.append(("http_link", 1))
    if any(word in text for word in URGENT_WORDS):
        found.append(("urgent", 1))
    if any(word in text for word in CREDENTIAL_WORDS):
        found.append(("credentials", 2))
    return found


def score(email: dict[str, str]) -> int:
    """Sum of the points of reasons(email)."""
    return sum(points for _, points in reasons(email))


def evaluate(emails: list[dict[str, str]], threshold: int) -> dict[str, float]:
    """Flag an email as phish when score >= threshold, compare with its label:

    {"tp": flagged + really phish, "fp": flagged but ham, "fn": missed phish, "tn": correctly passed ham,
     "precision": tp / (tp + fp) or 0.0 if nothing flagged, "recall": tp / (tp + fn) or 0.0 if no phish,
     "accuracy": (tp + tn) / len(emails)}   (the three ratios rounded to 3 decimals)
    """
    tp = fp = fn = tn = 0
    for e in emails:
        flagged, phish = score(e) >= threshold, e["label"] == "phish"
        if flagged and phish:
            tp += 1
        elif flagged:
            fp += 1
        elif phish:
            fn += 1
        else:
            tn += 1
    return {"tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "precision": round(tp / (tp + fp), 3) if tp + fp else 0.0,
            "recall": round(tp / (tp + fn), 3) if tp + fn else 0.0,
            "accuracy": round((tp + tn) / len(emails), 3)}


def main() -> None:
    with open(HERE / "emails.csv", newline="", encoding="utf-8") as f:
        emails = list(csv.DictReader(f))
    print("threshold  precision  recall  accuracy")
    for threshold in range(1, 9):
        r = evaluate(emails, threshold)
        print(f"{threshold:9}  {r['precision']:9.3f}  {r['recall']:6.3f}  {r['accuracy']:8.3f}")
    r = evaluate(emails, 4)
    print(f"at threshold 4: {r['tp']} phish caught, {r['fn']} missed, {r['fp']} legit emails wrongly flagged")
    missed = [e for e in emails if e["label"] == "phish" and score(e) < 4]
    if missed:
        print(f"example of a missed phish: {missed[0]['subject']!r} from {missed[0]['from_address']}")


if __name__ == "__main__":
    main()
