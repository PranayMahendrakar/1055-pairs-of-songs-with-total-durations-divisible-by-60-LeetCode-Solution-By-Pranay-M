class Solution:
    def numPairsDivisibleBy60(self, time: List[int]) -> int:
        # Count remainders when divided by 60
        remainders = [0] * 60
        count = 0
        
        for t in time:
            remainder = t % 60
            # Find complement that makes sum divisible by 60
            complement = (60 - remainder) % 60
            count += remainders[complement]
            remainders[remainder] += 1
        
        return count