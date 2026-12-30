def merge_once(tokens):
    # tokens: a list of symbols, like ["h", "u", "g", "_", "p", "u", "g"]
    # glue ONE kind of neighbour pair into a new symbol, everywhere it fits
    # return the new list of symbols
    if len(tokens) < 2:
        return tokens
    from collections import defaultdict
    count = defaultdict(int)
    last_end = defaultdict(lambda:-1)
    for i in range(1, len(tokens)):
        pair = (tokens[i-1],tokens[i])
        if i>last_end[pair]+1:
            count[pair]+=1
            last_end[pair]=i
    best_pair = max(count,key=count.get)
    res = []
    i = 0
    while i<len(tokens):
        if i+1<len(tokens) and (tokens[i],tokens[i+1]) == best_pair:
            res.append(tokens[i] + tokens[i+1])
            i+=2
        else:
            res.append(tokens[i])
            i+=1
    return res
