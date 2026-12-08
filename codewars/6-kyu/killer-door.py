def controller(events):
    res = ''
    direction = -1
    position = 0
    stop = True
    
    for i in events:
        
        if i == 'P':
            direction *= -1
            stop = not stop       
                
        elif i == 'O':
            direction *= -1
        
        if not stop:
            position += direction       
            if position == 0 or position == 5:
                stop = True
        res += str(position)
    return res