from query import call_llm
from name_search import get_name_in_db
import json
from name_selection import llm_select, fuzzy_matching

def name_extract(query:str):
    system_prompt = """
    You are a name extractor. Extract party names (company names or person names) from the user's question.

    Rules:
    - Return ONLY the extracted names in JSON format
    - Extract only the core company name, remove legal prefixes like:
    "Công ty", "TNHH", "Cổ phần", "CP", "CÔNG TY", "Tập đoàn", "Co.", "Ltd", "Corporation", "Inc"
    - If no party name found, return empty arrays
    - Do not add explanations or extra text

    Output format (JSON only, no extra text):
    {"company": [], "person": []}

    Examples:
    - Input: "Hợp đồng giữa Công ty TNHH Phú Tài và Nguyễn Văn A"
    Output: {"company": ["Phú Tài"], "person": ["Nguyễn Văn A"]}

    - Input: "Tổng giá trị hợp đồng của Tập đoàn FPT và VNPT"
    Output: {"company": ["FPT", "VNPT"], "person": []}

    - Input: "Số lượng hợp đồng trong năm 2024"
    Output: {"company": [], "person": []}

    - Input: "Công ty Cổ phần ABC XYZ ký với Trần Thị B"
    Output: {"company": ["ABC XYZ"], "person": ["Trần Thị B"]}
    """
    user_prompt = f"Extract name from this query: {query}"
    
    resp = call_llm(system_prompt, user_prompt)
    msg = resp["choices"][0]["message"]
    content = msg.get("content")
    name_dict = json.loads(content)
    company_names = name_dict["company"]
    person_names = name_dict["person"]
    return company_names
        

def name_match(query:str):
    names = name_extract(query)
    hits = get_name_in_db(names[0])
    print(fuzzy_matching(hits, names[0]))

name_match("Tổng giá trị hợp đồng công ty HƯNG VIỆT tham gia")