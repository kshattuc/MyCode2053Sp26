from car import Car
car1=Car("blue", "4_cylinder", 1000, 20)
car2=Car("purple", "V8", 1000, 10)
car3=Car("black", "4_cylinder", 50, 50)
carList=[car1,car2,car3]
print(carList[0])
print(carList[1])
carList[0].drive()
carList[1].drive()
print(carList[0].get_gas_tank())
print(carList[1].get_gas_tank())
print(carList[0].get_odometer())
print(carList[1].get_odometer())
