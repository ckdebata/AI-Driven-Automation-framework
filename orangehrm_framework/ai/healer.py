import requests
from ai.prompt_builder import build_prompt

def healed_locator(failed_locator, dom):
    try:
        response = requests.post("http://localhost:11434/api/generate", json={
            "model": "llama3",
            "prompt": build_prompt(failed_locator, dom),
            "stream": False
        }, timeout=15)
        
        if response.status_code == 200:
            data = response.json()
            healed = data.get("response", "").strip()
            if healed:
                return healed
    except Exception:
        pass
    
    return _fallback_heal(failed_locator, dom)

def _fallback_heal(failed_locator, dom):
    import re
    
    # Extract attribute and its value: @attr='value'
    attr_match = re.search(r"@(\w+)='([^']+)'", failed_locator)
    if not attr_match:
        return failed_locator
    
    attr_name = attr_match.group(1)
    attr_value = attr_match.group(2)
    
    # Extract keyword and normalize
    keyword = re.sub(r'[_\-]broken[_\-]*\d*', '', attr_value).lower()
    
    # Expand abbreviations
    abbrev_map = {'pwd': 'password', 'usr': 'username', 'user': 'username', 'pass': 'password', 'email': 'email'}
    keywords_to_try = [keyword]
    if keyword in abbrev_map:
        keywords_to_try.append(abbrev_map[keyword])
    
    # Find all instances of the attribute in dom  
    pattern = f'{attr_name}=["\']([^"\']*)["\']'
    matches = re.findall(pattern, dom)
    
    if not matches:
        return failed_locator
    
    # Try to find best match
    for kw in keywords_to_try:
        for match in matches:
            match_lower = match.lower()
            # Skip metadata
            if match_lower.startswith('_') or match_lower in ['csrf', 'viewport', 'referrer']:
                continue
            if kw in match_lower or match_lower in kw or match_lower == kw:
                return failed_locator.replace(f"@{attr_name}='{attr_value}'", f"@{attr_name}='{match}'")
    
    # Fallback: first non-metadata match
    for match in matches:
        if not match.lower().startswith('_') and match.lower() not in ['csrf', 'viewport', 'referrer']:
            return failed_locator.replace(f"@{attr_name}='{attr_value}'", f"@{attr_name}='{match}'")
    
    return failed_locator
