driver_name = input("Enter driver name: ")
destination = input("Enter destination: ")
distance = float(input("Enter distance(km): "))
consumption = float(input("Enter fuel consumption(L/100km): "))
fuel_price = float(input("Enter fuel price(KZT/L): "))

litres_needed = distance * consumption / 100
fuel_cost = litres_needed * fuel_price
cost_per_km = fuel_cost / distance

if distance < 100:
    category = "Short trip"
elif distance < 500:
    category = "Medium trip"
else:
    category = "Long trip"

print("Driver: ", driver_name)
print("Destination: ", destination.upper())
print("Distance: ", distance, "km")
print("Consumption: ", consumption, "L/100km")
print("Fuel price: ", fuel_price, "KZT/L")
print("Litres needed: ", litres_needed, "L")
print("Fuel cost: ", fuel_cost, "KZT")
print("Cost per km: ", cost_per_km, "KZT")
print("Category: ", category)

print("Cost breakdown:")
for km in range(100, int(distance) + 1, 100):
    cost_so_far = km * cost_per_km
    print(str(km) + " km → " + str(cost_so_far) + " KZT")

print() 
print("Destination uppercase : ", destination.upper())
print("Destination lowercase : ", destination.lower())
print("Length : ", str(len(destination)))

count_a = destination.lower().count('a')
print("Letter 'a' count : ", str(count_a))
