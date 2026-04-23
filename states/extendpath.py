def extendpath(graph,path,end,maxlen):
    if len(path) >= maxlen: return []
    for neighbor in graph[path[-1]]:
        if neighbor == end:
            return path + [end]
        if neighbor in path:
            continue
        augpath = path + [neighbor]
        expath = extendpath(graph,augpath,end,maxlen)
        if expath != []:
            return expath
    return []
