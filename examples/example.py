import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import enrich_lead

print(enrich_lead({'name': 'Sam', 'email': 'sam@globex.io', 'company': 'Globex'}))


