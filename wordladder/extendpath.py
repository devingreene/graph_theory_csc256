def extendpath(graph,path,end,maxlength):
    if len(path) >= maxlength: return []
    for neighbor in graph[path[-1]]:
        if neighbor == end:
            return path + [end]
        if neighbor in path:
            continue
        newpath = extendpath(graph,path + [neighbor],end,maxlength)
        if newpath != []:
            return newpath
    return []
