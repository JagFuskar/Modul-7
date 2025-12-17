
# 1. Deklarera ditt eget dictionary "car " med information om en bil 
# car = {
#   "brand": "Toyota",
#   "model": "hybrid",
#   "Year/Age": 2012
# }
# print(car["model"])



# 2. Skriv ut all data i din bil med print(car['nyckel']).
# car = {
#   "brand": "Toyota",
#   "model": "hybrid",
#   "Year/Age": 2012
# }
# print(car)

# 3. Går det att göra flera dictionaries i en lista? Försök att “nästla” dictionaries i en lista så du kan ha flera bilar

# cars = [
# {
#     "brand": "Toyota",
#     "model": "hybrid",
#     "Year/Age": 2012
# },
# {
#     "brand": "Koenigsegg",
#     "model": "power",
#     "Year/Age": 2019
# },
# {
#     "brand": "Ford",
#     "model": "silent",
#     "Year/Age": 2018
# }
# ]

# # 4. Skriv ut samtliga bilar på ett snyggt sätt
# for car in cars:
#     print(f"{car["brand"]} {car["model"]} {car["Year/Age"]}")

# 5. Gör så man kan lägga till bil
# cars = [
# {
#     "brand": "Toyota",
#     "model": "hybrid",
#     "Year/Age": 2012
# },
# {
#     "brand": "Koenigsegg",
#     "model": "power",
#     "Year/Age": 2019
# },
# {
#     "brand": "Ford",
#     "model": "silent",
#     "Year/Age": 2018
# }
# ]

# while True:
#     brand = str(input("Input new brand: "))
#     model = str(input("Input new model: "))
#     year = int(input("Input new year: "))

#     cars.append({
#         "brand": brand,
#         "model": model,
#         "Year/Age": year,
#     })

#     for car in cars:
#         print(f"{car["brand"]} {car["model"]} {car["Year/Age"]}")


# 6. Gör så man kan ta bort bil

# cars = [
# {
#     "brand": "Toyota",
#     "model": "hybrid",
#     "Year/Age": 2012
# },
# {
#     "brand": "Koenigsegg",
#     "model": "power",
#     "Year/Age": 2019
# },
# {
#     "brand": "Ford",
#     "model": "silent",
#     "Year/Age": 2018
# }
# ]

# while True:
#     number = 0
#     choice = str(input("Do you want to add or remove a car? + / - : "))
#     if choice == "-":
#         cars.pop(int(input("which car to remove (0, 1, 2, 3): ")))
#         for car in cars:   
#             print(f"{car['brand']} {car['model']} {car['Year/Age']}")
#             continue
#     elif choice == "+":
#         brand = str(input("Input new brand: "))
#         model = str(input("Input new model: "))
#         year = int(input("Input new year: "))

#     cars.append({
#         "brand": brand,
#         "model": model,
#         "Year/Age": year,
#     })

#     for car in cars:
#         print(f"{car["brand"]} {car["model"]} {car["Year/Age"]}")


# 7. Gör så man kan ändra bil
# cars = [
# {
#     "brand": "Toyota",
#     "model": "hybrid",
#     "Year/Age": 2012
# },
# {
#     "brand": "Koenigsegg",
#     "model": "power",
#     "Year/Age": 2019
# },
# {
#     "brand": "Ford",
#     "model": "silent",
#     "Year/Age": 2018
# }
# ]

# while True:
#     number = 0

#     for car in cars:
#         print(f"{car['brand']} {car['model']} {car['Year/Age']}")
#     choice = str(input("Do you want to change brand on a car? y / n : "))
#     if choice == "y" or choice == "Y":
#         cars[int(input("which car to change (0, 1, 2, 3): "))]["brand"] = str(input("New brand: "))
#         for car in cars:   
#             print(f"{car['brand']} {car['model']} {car['Year/Age']}")
#             break
#     elif choice == "n" or choice == "N":
#         for car in cars:   
#             print(f"{car['brand']} {car['model']} {car['Year/Age']}")
#             break


# 8. ÖVERKURS: Kan du göra dictionaries i dictionaries (nästlade dictionaries)? Vad är fördelen/nackdelen jämfört med i en lista?

# cars = { "Didi's car" :
# {
#     "brand": "Toyota",
#     "model": "hybrid",
#     "Year/Age": 2012
# },
#     "Isak's car" :
# {
#     "brand": "Koenigsegg",
#     "model": "power",
#     "Year/Age": 2019
# },
# }

# print(cars["Didi's car"]["model"])
# print(cars["Isak's car"]["brand"])