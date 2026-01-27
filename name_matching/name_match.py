from name_matching.query import call_llm
from name_matching.name_search import get_name_in_db
from name_matching.name_selection import fuzzy_matching, llm_select
import json

def name_extract(query:str):
    system_prompt = """
    You are a name extractor. Extract party names (company names or person names) from the user's question.

    Rules:
    - Return ONLY the extracted names in JSON format
    - Extract only the core company name, remove legal prefixes like:
    "Công ty", "TNHH", "Cổ phần", "CP", "CÔNG TY", "Tập đoàn", "Co.", "Ltd", "Corporation", "Inc"
    - Make sure to split the name if there's a missing space like : "AnLong" to "AnLong"
    - Make sure to remove excess space between the name like: "A n Lo ng" to "An Long"
    - If no party name found, return empty arrays
    - Do not add explanations or extra text

    Output format (JSON only, no extra text):
    {"company": []}

    Examples:
    - Input: "Hợp đồng của Công ty TNHH Phú Tài"
    Output: {"company": ["Phú Tài"]}

    - Input: "Hợp đồng của Công ty TNHH AnLong"
    Output: {"company": ["An Long"]}

    - Input: "Hợp đồng của Công ty TNHH A n Lo ng"
    Output: {"company": ["An Long"]}

    - Input: "Tổng giá trị hợp đồng của Tập đoàn FPT và VNPT"
    Output: {"company": ["FPT", "VNPT"]}

    - Input: "Số lượng hợp đồng trong năm 2024"
    Output: {"company": []}

    - Input: "Công ty Cổ phần ABC XYZ"
    Output: {"company": ["ABC XYZ"]}
    """
    user_prompt = f"Extract name from this query: {query}"
    
    resp = call_llm(system_prompt, user_prompt)
    msg = resp["choices"][0]["message"]
    content = msg.get("content")
    print("Content:==================== \n", content)
    name_dict = json.loads(content)
    company_names = name_dict["company"]
    return company_names
        

def name_match(query:str):
    names = name_extract(query)
    if len(names) == 0:
        return {
            "Extracted name": None,    
            "Retrieved names": [],
            "Matched names": [],
            "result": None
    }
    hits = get_name_in_db(names[0])
    similar_names = fuzzy_matching(hits, names[0])
    if len(similar_names) == 0:
        return {
            "Extracted name": names,    
            "Retrieved names": hits,
            "Matched names": [],
            "result": None
    }
    elif len(similar_names) == 1:
        return {
            "Extracted name": names,    
            "Retrieved names": hits,
            "Matched names": similar_names,
            "result": similar_names[0][0]
    }
    
    result = llm_select(similar_names, names[0])

    return {
        "Extracted name": names,    
        "Retrieved names": hits,
        "Matched names": similar_names,
        "result": result
    }

