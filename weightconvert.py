#weight converter

input_weight = float(input("Enter the weight: "))
input_unit = input("do u want to convert it to (K or L): ")

if input_unit == "K":
    input_weight = input_weight / 2.205
    input_unit = "KG"
elif input_unit == "L":
    input_weight = input_weight * 2.205
    input_unit = "LB"
else: 
    print(f"{input_weight} was not valid")

print (f"your weight is: {input_weight} {input_unit}")