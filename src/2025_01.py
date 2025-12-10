def move_dial_left(distance, point):
    if point == 0:
        return 99
    else:
     return point - distance


def move_dial_right(distance, point):
    if point == 99:
        return 0
    else:
        return point + distance

def move_dial(rotation, position):
    direction = rotation[0]
    distance = int(rotation[1:])

    for _ in range(distance):
        if direction == "L":
            position = move_dial_left(1, position)
        else:
            position = move_dial_right(1, position)
    return position

def run_rotation(rotation, position):
    new_position = move_dial(rotation, position)
    print(f"The dial is rotated {rotation} to point at {new_position}.")

def main():
    position = 50
    zero_count = 0
    print(f"The dial starts by pointing at {position}.")
    rotations = ["L68", "L30", "R48", "L5", "R60", "L55", "L1", "L99", "R14", "L82"]
    for rotation in rotations:
        position = move_dial(rotation, position)
        if position == 0:
            zero_count += 1
        print(f"The dial is rotated {rotation} to point at {position}.")
    print(f"\nThe password is {zero_count}")
if __name__ == "__main__":
    main()