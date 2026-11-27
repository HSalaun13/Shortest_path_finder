"""
This is my project, about finding the shortest path in a generated map, with movements, obstacles and boundaries of the map
"""
import datetime


game_map = [
    ["S", ".", ".", "#", "."],
    [".", ".", ".", "#", "."],
    ["#", "#", ".", ".", "."],
    [".", ".", ".", ".", "D"]
]


def calculate_distance(row, column, dest_row, dest_column):
      """
    Input: The player's position and the destination position.
    Process: Calculate the horizontal and vertical differences
    and add them together.
    Output: Return the distance between the two positions.
    """

    row_difference = dest_row - row
    column_difference = dest_column - column

    if row_difference < 0:
        row_difference = -row_difference

    if column_difference < 0:
        column_difference = -column_difference

    distance = row_difference + column_difference

    return distance


def display_map(game_map, row, column):
    """
    Input: The game map and the player's current position.
    Process: Go through the matrix and display each cell.
    Display P at the player's position.
    Output: Print the map in the terminal.
    """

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
    """
    Input: The new row and column of the player.
    Process: Check if the position is inside the map boundaries.
    Output: Return True if the position is valid, otherwise False.
    """

    if row >= 0 and row <= 3:
        if column >= 0 and column <= 4:
            return True

    return False


def good_pos(row, column, game_map):
     """
    Input: The new position and the game map.
    Process: Check if the selected cell contains an obstacle.
    Output: Return True if the position is free, otherwise False.
    """

    if game_map[row][column] == "#":
        return False

    return True


def player_movement(row, column, direction):
    """
    Input: The player's current position and the chosen direction.
    Process: Calculate the new row and column according to
    the direction entered.
    Output: Return the new position of the player.
    """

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
    """
    Input: The direction entered by the player.
    Process: Remove unnecessary spaces and convert the text
    to lowercase.
    Output: Return the normalized direction.
    """

    direction = direction.strip()
    direction = direction.lower()

    return direction


def is_valid_direction(direction):
    """
    Input: The direction entered by the player.
    Process: Compare the direction with the four possible
    movements.
    Output: Return True if the direction is valid, otherwise False.
    """

    if direction == "up" or direction == "down":
        return True

    if direction == "left" or direction == "right":
        return True

    return False


def count_moves(movement_history):
    """
    Input: The list containing the player's movements.
    Process: Count each movement in the list.
    Output: Return the total number of movements.
    """

    number_of_moves = 0

    for direction in movement_history:
        number_of_moves = number_of_moves + 1

    return number_of_moves


def save_game(movement_history):
    """
    Input: The list containing the movements of the completed game.
    Process: Get the current date and time and write the game
    information into the history file.
    Output: Save the game in game_history.txt.
    """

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
    """
    Input: The game history text file.
    Process: Read the file and count the completed games.
    Output: Display the previous games in the terminal.
    """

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
    """
    Input: The option entered by the user.
    Process: Display the menu and execute the selected option.
    Output: Start a game, display previous games or exit.
    """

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
     """
    Input: Predefined test values for the different functions.
    Process: Execute the tests and compare the results
    with the expected values.
    Output: Display OK or ERROR for each test.
    """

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
    """
    Input: The directions entered by the player.
    Process: Run the game, validate movements, update the
    player's position and record valid movements.
    Output: Display the completed game and save its history.
    """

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
