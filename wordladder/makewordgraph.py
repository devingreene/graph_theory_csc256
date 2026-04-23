def isadj(word1,word2):
    # word1 and word2 not equal (assumption)
    diff = 0
    for i in range(len(word1)):
        diff += int(word1[i] != word2[i])
        if diff > 1:
            return False
    return True

def makegraph(filename):
    graph = {}

    # Put all the words in a list
    wordlist = []
    with open(filename) as file:
        for line in file:
            line = line.strip()
            wordlist.append(line)

    # Initialize adjacency dictionary
    for word in wordlist:
        graph[word] = []
    
    # Make graph
    for i in range(len(wordlist)):
        for j in range(0,i):
            word1 = wordlist[i]
            word2 = wordlist[j]
            if isadj(word1,word2):
                graph[word1].append(word2)
                graph[word2].append(word1)
    
    return graph


