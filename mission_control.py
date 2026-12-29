agent_name = "avi"
mission_code = 333
distance_to_target = 1.4
mission_active_status = True
print(f"Name agent: {agent_name}.   Code: {distance_to_target}.     Distance: {mission_active_status}.      Condition mission: {mission_active_status}")
print("\nTypes: \nagent_name -", type(agent_name), "\nmission_code -", type(mission_code), "\ndistance_to_target -", type(distance_to_target), "\nmission_active_status -", type(mission_active_status))
travel_distance = distance_to_target * 2
print(f"\nTravel distance: {travel_distance}")
fuel_usage = 3
fuel_usage_mission = fuel_usage * travel_distance
print(f"\nFuel usage: {fuel_usage_mission}")
total_fuel = 10
total_fuel = total_fuel - fuel_usage_mission
print(f"\nRemaining fuel: {total_fuel}")
countdown = input("\nPlease enter the number of seconds until the task begins: ")
countdown = int(countdown)
seconds_countdown = countdown % 60
minutes_countdown = int(((countdown-seconds_countdown) / 60) % 60)
hours_countdown = int((((countdown-seconds_countdown) / 60) - minutes_countdown) / 60)
print(f"Task start time: {hours_countdown}:{minutes_countdown}:{seconds_countdown}")
distance = input("\nPlease enter the mission distance in kilometers: ")
distance = int(distance) * 0.621
print(f"Mission distance in miles: {distance}")
new_agent = input("\nPlease enter a new agent name: ")
print(f"New agent: {new_agent}.	Previous agent: {agent_name}.")
