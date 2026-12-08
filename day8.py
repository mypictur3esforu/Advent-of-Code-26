class day8:
    def solve1(input):
        input = input.splitlines()
        seed = list(input[0].split(': ')[1])
        passStart = int(input[1].split(': ')[1])
        passLength = int(input[2].split(': ')[1])
        # print(seed, passLength, passStart)

        i = -1
        while(len(seed)<passStart+passLength):
            i += 1
            for a in range(0, i+1):
                seed.append(seed[2 * i - a])
            # print(seed)

        password=''
        for a in range(0,passLength):
            password += seed[passStart+a-1]
        # print(password, password=='dceacbed')
        print(password)


    def solve(input):
        input = input.splitlines()
        seed = list(input[0].split(': ')[1])
        passStart = int(input[1].split(': ')[1]) + 100000000000000
        passLength = int(input[2].split(': ')[1])
        # print(seed, passLength, passStart)

        i = -1
        while(len(seed)<passStart+passLength):
            i += 1
            for a in range(0, i+1):
                seed.append(seed[2 * i - a])
            # print(seed)

        password=''
        for a in range(0,passLength):
            password += seed[passStart+a-1]
        # print(password, password=='dceacbed')
        print(password)

    print(100000000000000*2-1)
            

