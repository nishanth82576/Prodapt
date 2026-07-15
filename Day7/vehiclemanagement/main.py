from car import Car
from ev import EV

car1 = Car("Toyota","xyz",2020)
# car2 = Car("Honda", "Civic",2019)
ev1 = EV("Tesla","Model 3",2021,75)

print(car1.brand)

car1.set_owner("Alice")
print(car1.get_owner())


car1.start_engine()
car1.show_info()

ev1.show_info()
ev1.start_engine()
ev1.charge_battery()


# cars=[car1,car2]

# for car in cars:
#     car.start_engine()
#     car.show_info()