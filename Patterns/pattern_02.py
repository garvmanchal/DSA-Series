"""
*
**
***
****
"""

class Solution():
    def pattern2(self,n):
        for i in range(1):
            for j in range(1,n+1):
                print(j *"*")

          

def main():
    N = 2

    sol = Solution()
    sol.pattern2(N)


if __name__ == "__main__":
    main()
   




