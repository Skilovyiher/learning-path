def duplicate_count(text):
    
    from collections import Counter
    text = text.lower()
    cnt_text = Counter(text)
    cnt = 0
    for value in cnt_text.values():
        if value > 1:
            cnt += 1
    
    return cnt