
class CircleOps:
    PI = 3.14

    @staticmethod
    def getCircleArea(radius):
        area = CircleOps.PI * radius**2
        return area

    @staticmethod
    def getCirclePerimeter(radius):
        perimeter = 2 * CircleOps.PI * radius
        return perimeter

    @staticmethod
    def getSectorArea(radius, angle):
        sec_area = (angle/360) * CircleOps.PI * radius**2
        return sec_area

print(CircleOps.getCircleArea(5))
print(CircleOps.getSectorArea(5,30))
