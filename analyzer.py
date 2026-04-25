from collections import Counter

def analyze_logs(logs):
    """Analyze logs and count levels"""
    levels=Counter()
    error_messages=[]
    
    for line in logs:
        if not line:
            continue
        
        parts= line.split()
        level=parts[0].upper() #INFO/ERROR/WARNING
        message =" ".join(parts[1:])
        
        levels[level]+=1
        
        if level=="ERROR":
            error_messages.append(message)
            
    return levels,error_messages
    