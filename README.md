# Wumpus World Agent Project

A small game to show **Wumpus World**.  
Two types of agents inside:
- **Planning Agent**: uses logic and simple pathfinding.
- **Random Agent**: moves without much thinking, but remembers safe cells.

The game has a simple **Pygame** interface to watch the agent move, find gold, and go home.

---

## Demo Video
[Watch the demo]()

---

## Files structure
logic.py # Logic system (facts, rules)
planning.py # Planning Agent
RandomAgent.py # Random Agent
wumpus_world.py # The world rules
UI.py # Pygame UI
main.py # Start the game
images/ # Game images

---

## How to play
Begin → start game.
AI → use Planning Agent.
Random → use Random Agent.
Reset → new map.
Solve → let the agent run.
Pause / Resume → stop or continue.
Right side shows: score, what the agent get, mode, status, steps, time, memory.
