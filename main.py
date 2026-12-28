"""CRM lead enrichment and scoring."""


def enrich_lead(lead):
    email = lead.get('email', '')
    domain = email.split('@')[-1] if '@' in email else ''
    score = 0
    if lead.get('company'):
        score += 30
    if lead.get('title'):
        score += 30
    if domain and domain not in {'gmail.com', 'yahoo.com', 'outlook.com'}:
        score += 40
    return {**lead, 'domain': domain, 'score': score, 'segment': 'hot' if score >= 70 else 'warm' if score >= 40 else 'cold'}


def main():
    print(enrich_lead({'name': 'Ada', 'email': 'ada@acme.com', 'company': 'Acme', 'title': 'CTO'}))


if __name__ == '__main__':
    main()
