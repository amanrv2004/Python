def convert_temp(celcius):
    return celcius*9/5 + 32


celcius = float(input("Enter the celcius: "))
faren = convert_temp(celcius)
print(faren)