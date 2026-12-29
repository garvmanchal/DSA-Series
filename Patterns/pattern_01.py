"""
Pattern 1st : 
*****
*****
*****
*****
*****
"""
class Solution :

    def pattern1(self,n):
     
        for i in range(n):
            # outer loop for the rows
            for j in range(n):
            #  inner loop for the column    
                    print("*", end = "")
            print()

def main():
   N = 4 
   sol = Solution()
   sol.pattern1(N)

if __name__ == "__main__":
   main()

