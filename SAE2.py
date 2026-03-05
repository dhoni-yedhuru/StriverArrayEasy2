class Solution:
    def getSecondLargest(self, arr):
        sort = sorted(arr) #sort
        seti = set(sort)   #set = remove duplicates
        sort1 = sorted((list(seti))) #set --> List Covert
        if len(seti) == 1: #Set Laa Okke Element Untey -1
            return -1
        else:
            return sort1[-2] #sort1 Laa Last Nunchi Second Element
        
