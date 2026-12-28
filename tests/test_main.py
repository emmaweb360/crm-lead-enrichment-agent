import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import enrich_lead


def test_enrich_lead():
    lead = enrich_lead({'email': 'ada@acme.com', 'company': 'Acme', 'title': 'CTO'})
    assert lead['domain'] == 'acme.com'
    assert lead['segment'] == 'hot'
    assert enrich_lead({'email': 'a@gmail.com'})['segment'] == 'cold'
