from query import call_llm
from rapidfuzz import fuzz

import re

LEGAL_TERMS = r'\b(CÔNG TY|CTY|TNHH|CP|CỔ PHẦN|THƯƠNG MẠI|TM|SẢN XUẤT|SX|DỊCH VỤ|DV)\b'

def llm_select(names:list, query_name):
    if not names:
        return
    
    system_prompt = """You are a company name matching assistant for a database lookup system.

    TASK:
    Given a company name from a user's query and a list of candidate names from the database,
    select the correct matching company.

    RULES:
    1. Only select if the candidate TRULY matches the name in the query
    2. Ignore legal entity words: CÔNG TY, TNHH, CP, CỔ PHẦN, THƯƠNG MẠI, SẢN XUẤT, DỊCH VỤ, etc.
    3. Focus on the CORE NAME (e.g., "AN PHÁT", "MINH LONG", "MAY VIỆT")
    4. If no candidate is a good match, return "NONE"
    5. If multiple candidates are similar, choose the one that matches most closely
    6. Partial matches are acceptable if the core name is present
    - Query "An Phát" can match "CÔNG TY TNHH THƯƠNG MẠI AN PHÁT"
    - Query "May Việt" can match "CÔNG TY CỔ PHẦN MAY VIỆT TIẾN" only if no exact "MAY VIỆT" exists

    RESPONSE FORMAT:
    Return ONLY the name <NAME> or "NONE". No explanation."""

    formatted_names = "\n".join([f"{i+1}. {name}" for i, (name, score) in enumerate(names)])

    user_prompt = f"""Query name: "{query_name}"
    Candidates:
    {formatted_names}"""

    resp = call_llm(system_prompt, user_prompt)
    return resp['choices'][0]['message']['content']

    


def normalize_name(name):
    """
    Remove legal suffixes and generic terms appear in names
    """
    name = name.upper()
    name = re.sub(LEGAL_TERMS, '', name)
    name = re.sub(r'\s+', ' ', name).strip()
    return name

def fuzzy_matching(names:list, query_name):
    """
    Return names exceed the score threshold
    Solve:
    - Word order differences
    - Extra or missing words 
    - Partial match
    - Small spelling mistakes

    """
    query_name = normalize_name(query_name)
    result = []
    for name, score in names:
        name = normalize_name(name)
        score = fuzz.token_set_ratio(name, query_name)
        if score > 0:
            result.append((name, score))
    return result







