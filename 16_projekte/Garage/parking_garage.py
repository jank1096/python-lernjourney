from floor import Floor

class ParkingGarage:
    def __init__(self, totalFloors, spacesPerFloor) -> None:
        self.__totalFloors = totalFloors
        self.__spacesPerFloor = spacesPerFloor

        self.__floors = []
        for i in range(totalFloors):
            self.__floors.append(Floor(i,spacesPerFloor))

    def printStatus(self):
        print("-------- Parking Garage Satus --------\n")
        
        for floor in self.__floors:
            print(f"Floor {floor.getFloorNumber()}")
            for space in floor.getSpaces():
                print(space)

    def isWagenAlreadyParked(self, licensePlate):

        return any(
            space.getWagen().getLicensePlate() == licensePlate
            for floor in self.__floors
            for space in floor.getSpaces()
            if space.isOccupied()
        )

    def parkWagen(self, wagen):

        if self.isWagenAlreadyParked(wagen.getLicensePlate()):
            print(f"Error: Wagen with license plate {wagen.getLicensePlate()} is already parked." )
            return False
        
        for floor in self.__floors:
            for space in floor.getSpaces():
                if not space.isOccupied():
                    space.parkWagen(wagen)
                    print(f"Wagen: {wagen.getLicensePlate()} Parked Successfully.")
                    return True
        print(f"No free space available for wagen:{wagen.getLicensePlate()}")
        return False
    
    def removeWagen(self, licensePlate):

        if(not self.isWagenAlreadyParked(licensePlate)):
            print(f"Error: Wagen with license plate {licensePlate} is not parked.")
            return False
        
        for floor in self.__floors:
            for space in floor.getSpaces():
                if space.isOccupied() and space.getWagen().getLicensePlate() == licensePlate:
                    space.removeWagen()
                    print(f"Wagen: {licensePlate} removed successfully.")
                    return True
                
    
    def findWagenByLicensePlate(self,licensePlate):
        pass