import re
x=open("wl.txt").read()
y=open("word combinations.txt").read()


def npl(length): #npl= number permutation list
    ll=[]
    l=[]
    permutationCounter=0
    while(permutationCounter<length):
        loopCounter=0
        while(loopCounter<length):
            if permutationCounter==loopCounter:
                l.append('1')
            else:
                l.append('0')
            loopCounter+=1
        ll.append(l)
        l=[]
        permutationCounter+=1
    return ll

def permutationMaker(word):
    word=word
    numPermutationList=npl(len(word))
    #print "numPermutationList=",numPermutationList
    wordPermutationList=[]
    for j in range (len(numPermutationList)):
        temp="\\b"
        for i in range (len(word)):
            #print  "i=",i
            if numPermutationList[j][i]=='0':
                #print "word[i]=",word[i]
                temp=temp+word[i]
                #print "temp=",temp
            else:
                temp+='\w'
        temp+='\\b'
        wordPermutationList.append(temp)
    #print "wordPermutationList=",wordPermutationList
    return wordPermutationList
                
    
def autoCorrectPossiblities(word):
    possiblities=[]
    word=word
    if bool(re.search("\\b"+word+"\\b",x))==True:
    #if ("\\b"+word+"\\b") in x:
        #print "word "+word+" found in wl.txt"
        tList=[]
        tList.append(word)
        possiblities.append(tList)
        return possiblities[0]
    else:
        for i in permutationMaker(word):
            if (bool(re.search(i,x)))==True:
                possiblities.append(re.findall(i,x))
    #print possiblities
    finalList=[] #shouldnt be a list of list
    for lst in possiblities:
        for elements in lst:
            finalList.append(elements)
    return finalList

def isNear(a,b): #a and b are characters
    typo={'q':['q','w'],'w':['w','q','e'],'e':['e','w','r'],'r':['r','e','t'],'t':['t','r','y'],'y':['y','t','u'],'u':['u','y','i'],'i':['i','u','o'],'o':['o','i','p'],'p':['p','o','['],'a':['a','s'],'s':['s','a','d'],'d':['d','s','f'],'f':['f','d','g'],'g':['g','f','h'],'h':['h','g','j'],'j':['j','h','k'],'k':['k','j','l'],'l':['l','k',';'],'z':['z','x'],'x':['x','z','c'],'c':['c','x','v'],'v':['v','c','b',' '],'b':['b','v','n',' '],'n':['n','b','m',' '],'m':['m','n',',',' ']}
    counter=0
    for i in typo[a]:
        if i==b:
            return True
    return False

def areNear(word1,word2):
    index=0
    while(index<len(word1)):
        if (isNear(word1[index],word2[index])==False):
            return False
        index+=1
    return True

def arePossible(word,nextWord):
    if (bool(re.search("\\b"+word+"\\s"+nextWord+"\\b",y)))==True:
        return True
    else:
        return False

#ll is list of list of possible corrections
while(True):
    ll=[]
    inputStringList=input().split(' ')
    if len(inputStringList)>1:
        for i in inputStringList:
            ll.append(autoCorrectPossiblities(i))
    else:
        ll.append(autoCorrectPossiblities(inputStringList[0]))
    #print ll
    #i kove tou
    #[['i'], ['cove', 'love', 'move'], ['lou', 'you', 'thu', 'toe', 'tom', 'ton', 'too', 'top', 'toy']]
    #absolutely correct till here

    inputIndex=0
    toPrint=[]
    for l in ll:
        #suppose we are in list 1
        #l is like ['cove', 'love', 'move']
        possiblityCounter=0
        for word in l:
            if (areNear(word,inputStringList[inputIndex]))==True:
                temp=word
                possiblityCounter+=1
        if possiblityCounter==0:
            toPrint.append('~'+inputStringList[inputIndex]+'~')
        if possiblityCounter>1:
            if inputIndex==0:
                toPrint.append('~'+inputStringList[inputIndex]+'~')
            else:
                for words in ll[inputIndex]:
                    #print "inputIndex", inputIndex
                    #print "words",words
                    #print "inputStringList[inputIndex]",inputStringList[inputIndex]
                    #print areNear(inputStringList[inputIndex],words)
                    #print ll
                    if areNear(inputStringList[inputIndex],words)==True:
                        #print "                                                                        entered language database"
                        if arePossible(toPrint[inputIndex-1],words)==True:
                            toPrint.append(words)
                            break
                if len(toPrint)==inputIndex:
                    toPrint.append('~'+inputStringList[inputIndex]+'~')
        if possiblityCounter==1:
            toPrint.append(temp)
        inputIndex+=1

    for words in toPrint:
        print (words),
    print ("\n"),

##i sm foing to mumbai
##i am doing to mumbai       
            
            
        
