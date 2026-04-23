def makegraph(filename):
    graph = {}

    with open(filename) as file:
        for line in file:
            line = line.strip()
            state1,_,state2 = line.partition(",")

            if state2 == '': # AK and HI
                graph[state1] = []
                continue

            # Initialize value to empty list if not yet in dictionary
            if state1 not in graph:
                graph[state1] = []

            if state2 not in graph:
                graph[state2] = []

            # Both directions
            graph[state1].append(state2)
            graph[state2].append(state1)

    return graph
