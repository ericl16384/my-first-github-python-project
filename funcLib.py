from datetime import datetime
from getpass import getpass
import hashlib

def append(file,content):
    file = open(file,"a")
    file.write(content)
    file.close()
    return

def read(file,split = True):
    file = open(file)
    i = file.read()
    file.close()
    if split:
        i = i.split("\n")
        if isinstance(i,str):
            i = [i]
    return i

def write(file,content):
    file = open(file,"w")
    file.write(content)
    file.close()
    return

def query(query,possibilities=[],response=True,state=0):
    #States
    #0 Normal
    #1 Opposite
    #2 Anything
    while True:
        i = input(query + "\n>>> ")
        print()
        if state == 0:
            for x in range(len(possibilities)):
                if i == possibilities[x]:
                    return i
        if state == 1:
            doReturn = True
            for x in range(len(possibilities)):
                if i == possibilities[x]:
                    doReturn = False
                    break
            if doReturn:
                return i
        if state == 2:
            return i
        if response == True:
            print("Select one of these possiblities:")
            for x in range(len(possibilities)):
                print("  " + possibilities[x])
            print()
        else:
            print(response + "\n")

def passQuery(query,possibilities,response,state = 0):
    #States
    #0 Normal
    #1 Opposite
    #2 Anything
    while True:
        i = hashlib.sha512(getpass(query + "\n>>> ").encode()).hexdigest()
        print()
        if state == 0:
            for x in range(len(possibilities)):
                if i == possibilities[x]:
                    return i
        if state == 1:
            doReturn = True
            for x in range(len(possibilities)):
                if i == possibilities[x]:
                    doReturn = False
                    break
            if doReturn:
                return i
        if state == 2:
            return i
        print(response + "\n")

def now():
    x = datetime.now()
    x = str(x)
    x = x.split()
    x[0] = x[0].split("-")
    x[len(x)- 1] = x[len(x)- 1].split(":")
    date = [x[0][0],x[0][1],x[0][2],x[1][0],x[1][1],x[1][2]]
    separator = "."
    returnDate = separator.join(date)
    return returnDate

def lineIntersection(line1,line2):
    xdiff = (line1[0][0] - line1[1][0],line2[0][0] - line2[1][0])
    ydiff = (line1[0][1] - line1[1][1],line2[0][1] - line2[1][1])

    def det(a,b):
        return a[0]*b[1]-a[1]*b[0]

    div = det(xdiff,ydiff)
    if div == 0:
        return None

    d = (det(*line1),det(*line2))
    x = det(d,xdiff)/div
    y = det(d,ydiff)/div
    return x,y
