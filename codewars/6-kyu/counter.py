def get_char_count(strng: str) -> dict[int, list[str]]:
    from collections import Counter, defaultdict
    
    strng = strng.lower()
    new_str = defaultdict(list)
    count = Counter(strng)

    
    
    for key, value in count.items():
        if key.isalnum():
            new_str[value].append(key)
    
    for key in new_str.keys():
        new_str[key].sort()
        
    return new_str