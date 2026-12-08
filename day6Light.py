class Light:

    def __init__(self, value):
        self.value = value
        self.neighbors = []

    def addNeighbor(self, neis):
        for i in neis:
            add = True 
            for z in self.neighbors:
                if(i.value == z.value): add = False
            if add: 
                self.neighbors.append(i)
                i.addNeighbor([self])

    def findSimilarNeighbor(self, nei, exclude):
        # ans = 
        for n in nei.neighbors:
            for i in self.neighbors:
                if(n==i and n != exclude): return i
        return None


    def findNewNeighbors(self, neis):
        """
        Finds Neighbor-Elements that are not the ones provided

        Args:
            neis: The Neighbors not to look for 
        """
        ans = self.neighbors
        for n in neis:
            for i in self.neighbors:
                if(n==i): 
                    ans.remove(i)
        return ans 




