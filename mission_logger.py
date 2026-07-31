missions = []
CRITICAL_BATTERY = 20
begin = input("Would you like to input a mission (y/n)? ")

while begin == "y":
    
        pilot_name = input("Pilot Name: ")
        flight_time = int(input("Flight Time(min): "))
        max_altitude = int(input("Max Altitude: "))
        battery_remaining = int(input("Battery Remaining(%): "))

        mission = {
            "pilot_name": pilot_name, 
            "flight_time": flight_time, 
            "max_altitude": max_altitude, 
            "battery_remaining": battery_remaining}

        missions.append(mission)
        begin = input("Would you like to input a mission (y/n)? ")

def total_missions(missions):
    count = 0
    for mission in missions:
        count += 1
    return count

def avg_flight_time(missions):
    total_flight_time = 0
    count = total_missions(missions)
    if count == 0:
        return 0
    for mission in missions:
        total_flight_time += mission["flight_time"]
    avg_flight = total_flight_time / count
    return avg_flight

def longest_flight(missions):
    longest = 0
    longest_pilot = ""
    for mission in missions:
        if longest < mission["flight_time"]:
            longest = mission["flight_time"] 
            longest_pilot = mission["pilot_name"]
    return (f"{longest_pilot} - {longest} min")
        
def highest_altitude(missions):
    highest = 0
    for mission in missions:
        if highest < mission["max_altitude"]:
            highest = mission["max_altitude"]
    return highest

def lowest_battery(missions):
    lowest = 100
    for mission in missions:
            if lowest > mission["battery_remaining"]:
                lowest = mission["battery_remaining"]
    return lowest

def critical_battery_count(missions):
    count = 0
    for mission in missions:
        if mission["battery_remaining"] < CRITICAL_BATTERY:
            count +=1
    return count

total = total_missions(missions)
average = avg_flight_time(missions)
highest = highest_altitude(missions)
lowest = lowest_battery(missions)
longest = longest_flight(missions)
critical_batteries = critical_battery_count(missions)

print("\n===== Mission Summary =====")
print(f"\nTotal Missions: {total}")
print(f"Average Time of Flight: {average:.1f} min")
print(f"Longest Flight: {longest}")
print(f"Highest Altitude: {highest}")
print(f"Lowest Battery: {lowest}%")
print(f"Critical Battery Count: {critical_batteries}")
print("\n===========================")

