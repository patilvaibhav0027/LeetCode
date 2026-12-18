class Solution:
    def countBits(self, n: int) -> list[int]:

        def hammingWeight(n: int) -> int:
            count = 0

            while(n != 0):
                if n & 1 == 1:
                    count +=1
                n >>= 1
            return count


        arr=[0] * (n+1)
        for i in range (n + 1):
            count = hammingWeight(i)
            arr[i] = count

        return arr