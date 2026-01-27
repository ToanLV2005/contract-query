from name_matching.query import call_llm
from rapidfuzz import fuzz

import re

LEGAL_TERMS = r'\b(CÔNG TY|CTY|TNHH|CP|CỔ PHẦN|THƯƠNG MẠI|TM|SẢN XUẤT|SX|DỊCH VỤ|DV)\b'

def llm_select(names:list, query_name):
    if not names:
        return
    
    system_prompt = """You are a company name matching assistant.

TASK: Select the correct company from the candidate list that matches the query name.

RULES:
1. Ignore legal entity prefixes: CÔNG TY, TNHH, CP, CỔ PHẦN, THƯƠNG MẠI, SẢN XUẤT, etc.
2. Focus on the CORE NAME only (e.g., "AN PHÁT", "MINH LONG")
3. Prioritize EXACT MATCH with the core more than partial match: "minh long" match "MINH LONG" rather than "MINH LONG TIẾN"
3. Handle REVERSED/WRONG WORD ORDER: "Phát An" should match "AN PHÁT"
4. Handle MISSING DIACRITICS: "An Phat" should match "AN PHÁT", "May Viet" should match "MAY VIỆT"
5. Choose the candidate whose core name matches most closely
6. If no candidate matches, respond with exactly: NONE

STRICT OUTPUT FORMAT:
- You MUST respond with ONLY ONE of the following:
  1. The EXACT full name from the candidate list (copy exactly as shown)
  2. The word NONE
- Do NOT add any explanation, punctuation, quotes, or extra text
- Do NOT return a tuple with the name and score like this (<NAME>, <SCORE>)
- Do NOT modify the company name in any way

EXAMPLES:
Query: "An Phát" | Candidates: 1. CÔNG TY TNHH AN PHÁT → Output: CÔNG TY TNHH AN PHÁT
Query: "Phat An" | Candidates: 1. CÔNG TY TNHH AN PHÁT → Output: CÔNG TY TNHH AN PHÁT
Query: "An Phat" | Candidates: 1. CÔNG TY TNHH AN PHÁT → Output: CÔNG TY TNHH AN PHÁT
Query: "May Viet" | Candidates: 1. CÔNG TY CỔ PHẦN MAY VIỆT → Output: CÔNG TY CỔ PHẦN MAY VIỆT
Query: "Samsung" | Candidates: 1. CÔNG TY TNHH AN PHÁT → Output: NONE"""
    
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
        score = fuzz.token_set_ratio(normalize_name(name), query_name)
        if score > 50:
            result.append((name, score))
    return result







