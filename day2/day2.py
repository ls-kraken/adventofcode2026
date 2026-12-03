
waypoints_order = {"r": 1,"o": 2,"y": 3,"g": 4,"b": 5,"v": 6}

total_travel = 0

current_point = "r"

with open("program.csv", mode="r", encoding="utf-8") as file:
    while char := file.read(1):
        if current_point == char:
            total_travel += 6
        else:
            current_point_value = waypoints_order[current_point]
            char_value = waypoints_order[char]
            distance = char_value - current_point_value
            if distance < 0:
                distance = distance + 6
            total_travel = total_travel + distance
        current_point = char

        print(total_travel)

