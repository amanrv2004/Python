
def convert_to_seconds(minutes):
    seconds = minutes * 60
    return seconds
duration = int(input("Enter the duration: "))
result = convert_to_seconds(duration);
print("Total Seconds: ",result)