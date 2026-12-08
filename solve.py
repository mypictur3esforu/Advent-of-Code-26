from day6Light import Light
from day8 import day8
class solve:

    def solve(input):
        day8.solve(input)

    
    #day1
    def solveDay1(text):
        lines = text.splitlines()
        nums = [0 for _ in range(1000)]
        for line in lines:
            num =  int(line)
            nums[num]+=1
        top = [[99999, 0],[99999, 0],[99999, 0]]
        count = -1
        for i in nums:
            count+=1
            if i < top[0][0] and i > 0:
                top[0]=[i, count]
            if top[0][0] < top[1][0]:
                top[0], top[1] = top[1], top[0]
            if top[1][0] < top[2][0]:
                top[1], top[2] = top[2], top[1]

        print(top)
        print(top[0][1]*top[1][1]*top[2][1])

    # day 6
    lights = []
    def solveDay6(text):
        input = [[[int(value) for value in part.split(',')] for part in line.split('-')] for line in text.splitlines()]
        # print(input)

        for line in input:
            mainLight = solve.getLight(solve.lights, line[0][0])
            # solve.lights.append(mainLight)
            neis = []
            for light in line[1]:
                l = solve.getLight(solve.lights, light)
                neis.append(l)
            mainLight.addNeighbor(neis)
        solve.createSolution(solve.lights)


    @staticmethod
    def findLight(lights, value:int):
        for l in lights:
            if(l.value == value): return l
        return None

    @staticmethod
    def getLight(lights, value:int):
        light = solve.findLight(lights, value)
        if (light == None): 
            light = Light(value)
            solve.lights.append(light)
        return light

    @staticmethod
    def createSolution(lights: Light):
        corner = None
        for l in lights:
            if(len(l.neighbors) == 2): 
                n3 = l
                break
        n2 = n3.neighbors
        steps = [n3]
        while True:
            n3 = n2[0].findSimilarNeighbor(n2[1], n3)
            steps.append(n3.value)
            n2 = n3.findNewNeighbors(n2)
            if len(n2) < 1: break
        print(steps)
        print(steps[int(len(steps)/2)])





        

            
