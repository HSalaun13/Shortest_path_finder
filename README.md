# Shortest_path_finder

If we where in a world without google map or satelite gps, finding the shortest path between two point would be a real problem to go through a city in a hurry, finding a route in a maze etc.

For this project, a map is represented as a matrix. Each position of the matrix represents a location that can either be accessible or blocked by an obstacle. The obstacle can be buildings, water flow, construction, etc. The user provides a starting point and a destination point, and the program determines a possible path between them using loops, files to have trajects historic, a map randomiser, .

The main problem is to find the shortest possible path from the starting point to the destination while avoiding obstacles and staying within the limits of the map.

This project is interesting because I don't have good orientation sense so I often take a route 2 times longer than the fastest when I don't use google maps of if I don't have connexion, and also i want to do like a what if google maps and all geolocalisation were just at their begining 

Algorithm  
1. Initialize the player's position
2. Show menu
3. If option 1 is choosen, start the game
4. Show map and the distance to destination
5. Ask player for a direction
6. Check the direction with the map boundaries and obsatcles
7. update the position and movement history
8. Repeat until the destination is reached
9. Save the game in a file
10. Return to the menu

Exemple of use :
Choose an option : 1
(The player start at the postition (0,0) on the top left of the map)
Movements:
down
right
right
down
right
right
down

The player reaches the destination in 7 movement 


The utilisation of files : 
I use the file game_history.txt to save the games completed.
The save contains the date and the time, the number of movements and the directions used

The utilisation of libraries :
The program uses the pytthon library datetime to keep on record the date and the time of each games completed.
No external library installation is required

HOW TO RUN :

run this command in the projet directoy :

python Shortest_path_finder.py

Then the program will run the tests, and then display the menu


