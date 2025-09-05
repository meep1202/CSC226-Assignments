''' 
Hayden Fee
2025/06/07
Comparing Linear Probing with Double Hashing

For small enough values of the load factor α, the performance of linear probing is equivalent to the performance of double hashing.
α = # elements/table size
α always less than one in double hashing and linear probing

Assuming α < 0.5 for this experiment

Separate files written in order to copy and paste to google sheets

'''

import timeit
import random

doubleHashSetup = '''
h1 = 211 # 0.5 < 100/h1, h1 > 200, closest prime to 200 is 211
h2 = 199 # closest prime under 211

def doubleHash(inpot, result, h1, h2):
    if result[inpot%h1] == -1:
        result[inpot%h1] = inpot
        return
    i = 0
    while result[(inpot%h1 + i*(1+inpot%h2))%h1] != -1:
        i += 1
    result[(inpot%h1 + i*(1+inpot%h2))%h1] = inpot
'''


linearProbeSetup = '''
h1 = 211 # 0.5 < 100/h1, h1 > 200, closest prime to 200 is 211

def linearProbe(inpot, result, h1):
    if result[inpot%h1] == -1:
        result[inpot%h1] = inpot
        return
    i = 0
    while result[(inpot%h1 + i)%h1] != -1:
        i += 1
    result[(inpot%h1 + i)%h1] = inpot
'''


def main(): # Function Testing
    doublefile = open("DoubleHash.txt", "w") # Open Files
    linearfile = open("LinearProbe.txt", "w")
    for x in range(1000): # Test and output 1000 times
        rando = []
        for i in range(100):
            rando.append(random.randint(0,210)) # Random array
        execute = '''
rando = ''' + str(rando) + '''
result = [-1]*h1
i = 0
while(i<100):
    doubleHash(rando[i], result, h1, h2)
    i += 1
    ''' # Set code to be executed every iteration
        doublefile.write(str(timeit.timeit(stmt=execute, setup=doubleHashSetup, number=10000)) + "\n") # Write to file

        execute = '''
rando = ''' + str(rando) + '''
result = [-1]*h1
i = 0
while(i<100):
    linearProbe(rando[i], result, h1)
    i += 1
    ''' # Set code to be executed every iteration
        linearfile.write(str(timeit.timeit(stmt=execute, setup=linearProbeSetup, number=10000)) + "\n") # Write to file
    doublefile.close()
    linearfile.close()


if __name__ == "__main__":
    main()
