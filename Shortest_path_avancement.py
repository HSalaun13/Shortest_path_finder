
import datetime


game_map = [
    ["S", ".", ".", "#", "."],
    [".", ".", ".", "#", "."],
    ["#", "#", ".", ".", "."],
    [".", ".", ".", ".", "D"]
]


def calculate_distance(row, column, dest_row, dest_column):
    """Calculate the distance to the destination (calculations)."""

    row_difference = dest_row - row
    column_difference = dest_column - column

    if row_difference < 0:
        row_difference = -row_difference

    if column_difference < 0:
        column_difference = -column_difference

    distance = row_difference + column_difference

    return distance


def display_map(game_map, row, column):
    """Display the map and the player's position (matrix, loops)."""

    row_index = 0

    for map_row in game_map:
        column_index = 0
        display_line = ""

        for cell in map_row:
            if row_index == row and column_index == column:
                display_line = display_line + "P "
            else:
                display_line = display_line + cell + " "

            column_index = column_index + 1

        print(display_line)
        row_index = row_index + 1


def is_valid_move(row, column):
    """Check if the position is inside the map (conditionals)."""

    if row >= 0 and row <= 3:
        if column >= 0 and column <= 4:
            return True

    return False


def good_pos(row, column, game_map):
    """Check if the position is free of obstacles."""

    if game_map[row][column] == "#":
        return False

    return True


def player_movement(row, column, direction):
    """Calculate the new position according to the direction."""

    new_row = row
    new_column = column

    if direction == "up":
        new_row = row - 1

    elif direction == "down":
        new_row = row + 1

    elif direction == "left":
        new_column = column - 1

    elif direction == "right":
        new_column = column + 1

    return new_row, new_column


def normalize_direction(direction):
    """Clean the player's input (string manipulation)."""

    direction = direction.strip()
    direction = direction.lower()

    return direction


def is_valid_direction(direction):
    """Check if the direction is valid (string comparison)."""

    if direction == "up" or direction == "down":
        return True

    if direction == "left" or direction == "right":
        return True

    return False


def count_moves(movement_history):
    """Count the movements stored in a list (list, loop)."""

    number_of_moves = 0

    for direction in movement_history:
        number_of_moves = number_of_moves + 1

    return number_of_moves


def save_game(movement_history):
    """Save the completed game in a text file (files, library)."""

    current_date = datetime.datetime.now()
    date_text = current_date.strftime("%Y-%m-%d %H:%M")

    file = open("game_history.txt", "a")

    file.write("Game completed: " + date_text + "\n")
    file.write("Moves: " + str(count_moves(movement_history)) + "\n")
    file.write("Directions: ")

    for direction in movement_history:
        file.write(direction + " ")

    file.write("\n--------------------\n")

    file.close()

    print("Game saved.")


def display_saved_games():
    """Read and display previous games (files, strings)."""

    try:
        file = open("game_history.txt", "r")

        number_of_games = 0

        print("\nPrevious games:")

        for line in file:
            if "Game completed" in line:
                number_of_games = number_of_games + 1

            print(line, end="")

        file.close()

        print("\nNumber of saved games:", number_of_games)

    except FileNotFoundError:
        print("\nNo saved games yet.")


def menu():
    """Display the menu and process the player's choice."""

    choice = ""

    while choice != "3":
        print("\n===== SHORTEST PATH FINDER =====")
        print("1. Start game")
        print("2. Previous games")
        print("3. Exit")

        choice = input("Choose an option: ")
        choice = choice.strip()

        if choice == "1":
            main()

        elif choice == "2":
            display_saved_games()

        elif choice == "3":
            print("Goodbye!")

        else:
            print("Invalid option.")


def tests():
    """Test the main functions with simple test cases."""

    print("\n===== TESTS =====")

    if calculate_distance(0, 0, 3, 4) == 7:
        print("Distance test: OK")
    else:
        print("Distance test: ERROR")

    if is_valid_move(2, 3) == True:
        print("Valid position test: OK")
    else:
        print("Valid position test: ERROR")

    if is_valid_move(5, 2) == False:
        print("Outside map test: OK")
    else:
        print("Outside map test: ERROR")

    if good_pos(0, 1, game_map) == True:
        print("Free position test: OK")
    else:
        print("Free position test: ERROR")

    if good_pos(0, 3, game_map) == False:
        print("Obstacle test: OK")
    else:
        print("Obstacle test: ERROR")

    new_row, new_column = player_movement(1, 1, "right")

    if new_row == 1 and new_column == 2:
        print("Movement test: OK")
    else:
        print("Movement test: ERROR")

    if normalize_direction("  UP  ") == "up":
        print("String test: OK")
    else:
        print("String test: ERROR")

    if is_valid_direction("left") == True:
        print("Direction test: OK")
    else:
        print("Direction test: ERROR")

    movement_history = ["right", "down", "left"]

    if count_moves(movement_history) == 3:
        print("List test: OK")
    else:
        print("List test: ERROR")

    print("================\n")


def main():
    """Run one game of Shortest Path Finder."""

    row = 0
    column = 0

    destination_row = 3
    destination_column = 4

    movement_history = []

    print("\nReach D and avoid the obstacles (#).")

    while row != destination_row or column != destination_column:

        display_map(game_map, row, column)

        distance = calculate_distance(
            row, column, destination_row, destination_column
        )

        print("Distance to destination:", distance)
        print("Number of moves:", count_moves(movement_history))

        direction = input(
            "Enter a direction (up, down, left, right): "
        )

        direction = normalize_direction(direction)

        if is_valid_direction(direction):

            new_row, new_column = player_movement(
                row, column, direction
            )

            if is_valid_move(new_row, new_column):

                if good_pos(new_row, new_column, game_map):
                    row = new_row
                    column = new_column
                    movement_history.append(direction)

                else:
                    print("There is an obstacle.")

            else:
                print("You cannot leave the map.")

        else:
            print("Invalid direction.")

    display_map(game_map, row, column)

    print("\nYou reached the destination!")
    print("Total moves:", count_moves(movement_history))

    save_game(movement_history)


tests()
menu()
