class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = []
        for i in range(len(position)):
            cars.append((position[i],speed[i]))
        cars.sort()
        idx = len(cars)-1
        res = []
        while idx >=1:

            if (target - cars[idx][0])/cars[idx][1] >= (target - cars[idx-1][0])/cars[idx-1][1]:
                carfleet = cars.pop()
                cars.pop()
                cars.append(carfleet)
            else:
                res.append(cars[idx])
                cars.pop()
            idx-=1
        if len(cars) == 1:
            res.append(cars)
        return len(res)