class Solution:
    def numWaterBottles(self, numBottles: int, numExchange: int) -> int:
        full = numBottles
        empty = numBottles

        while empty >= numExchange:
            bottles = empty // numExchange
            empty = empty % numExchange
            full += bottles
            empty += bottles

        return full