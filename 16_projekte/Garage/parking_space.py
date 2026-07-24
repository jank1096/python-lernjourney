class ParkingSpace:

    def __init__(self, spaceNumber) -> None:
        self.__spaceNumber = spaceNumber
        self.__isOccupied = False
        self.__wagen = None
    
    def isOccupied(self):
        return self.__isOccupied
    
    def getWagen(self):
        return self.__wagen
    
    def getSpaceNumber(self):
        return self.__spaceNumber
    
    def parkWagen(self, wagen):
        self.__wagen = wagen
        self.__isOccupied = True
    
    def removeWagen(self):
        parkedWagen = self.__wagen
        self.__wagen = None
        self.__isOccupied = False
        return parkedWagen
    
    def __str__(self) -> str:
        return f"Space: {self.__spaceNumber}, status: {"Occupied" if self.__isOccupied else "Free"}, Wagen: {self.__wagen}"