class vehicle:
    def __init__(self,name,max_ultraspeed,mileage):
        self.name=name
        self.max_ultraspeed=max_ultraspeed
        self.mileage=mileage
class Bus(vehicle):
    pass
school_bus=Bus("School BMW",190,14)
print("Vehicle Name:",school_bus.name,"speed",school_bus.max_ultraspeed,"milage",school_bus.mileage)
