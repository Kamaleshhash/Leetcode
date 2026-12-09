class Solution(object):
    def numberOfSteps(self, num):
        def Zerored(n):
            count = 0
            while n!=0:
                if n%2==0:
                    n =n/2
                    count +=1
                else:
                    n = n-1
                    count +=1

                
            return count

        n = num
        return Zerored(n)    
