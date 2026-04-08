class Flight():
    def __init__(self,capacity):
        self.capacity = capacity
        self.passengers = []

    def add_passenger(self,name):
        if not self.open_seats():
            return False
        else:
            self.passengers.append(name)
            return True

    def open_seats(self):
        return (self.capacity - len(self.passengers))     

flight = Flight(3)
people = ["Harry", "Jhon", "Dharun", "Nancy"]

for x,person in enumerate(people,start=1):
    if flight.add_passenger(person):
        print(f"Successfully added {x}. {person}")
    else:
        print(f"Out of seats, unable to add {x}. {person}")