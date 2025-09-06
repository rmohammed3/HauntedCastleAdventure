Haunted Castle Adventure Game

Final Project - Python Programming
Author: Raheemuddin Mohammed
Date: September 5, 2025

Game Overview

Haunted Castle Adventure is a text-based Python game where you explore a spooky castle, collect magical items, and battle the ghost king.
You’ll begin at the entrance and move through rooms like the Hallway, Armory, Library, and Throne Room.

Your goal: survive the adventure, defeat the ghost king, and escape the haunted castle!

How to Run the Game
python adventure_game.py

Available Commands
go [direction]     - Move to another room. Example: go north  
get [item]         - Pick up an item in the room. Example: get torch  
look               - Describe the current room again  
inventory          - Show the items you have collected  
health             - Show your current health status  
fight              - Fight the enemy (only works in the Throne Room)  
help               - Show this help message  
quit               - Exit the game 

Room Navigation Map
Entrance
  |
Hallway
 /   \
Library  Armory
  |
Throne Room
Entrance → go north → Hallway

Hallway → go east → Armory (get sword)

Hallway → go west → Library (get spellbook)

Hallway → go north → Throne Room (fight ghost king)


Game Logic Summary
Player starts with 100 health.

Items like torch, spellbook, and sword can be collected.

You need a sword to defeat the ghost king in the Throne Room.

If you fight without a sword, you lose health.

If your health drops to 0, Game Over.

Project Structure
├── adventure_game.py
├── README.md

Completed Features
Room movement (north, south, east, west)
Item pickup and inventory
Health tracking
Enemy battle logic
Help system with commands
Input validation
Game over scenario

