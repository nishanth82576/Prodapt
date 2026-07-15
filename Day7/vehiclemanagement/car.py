class Car:
    def __init__(self, brand, model, year, owner=None):
        self.brand = brand
        self.model = model
        self.year = year
        self.__owner=owner
        
    def start_engine(self):
        print(f"The engine of the {self.brand} {self.model} is starting..")

    def show_info(self):
        print(f"Car Info: {self.brand} {self.model}")

    def set_owner(self, owner):
        if not self.__owner:
            self.__owner = owner # Set the owner of the car
        print(f"The care already has an owner: {self.__owner}. Cannot Change owner")


    def get_owner(self):
        return self.__owner