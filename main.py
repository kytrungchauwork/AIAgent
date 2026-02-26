from game import *
from BFS import BFS
from DFS import DLS, IDS
from UCS import UCS
from A_star import A_star
import GUI

import tracemalloc # dùng đo bộ nhớ, có thể xem xét dùng thư viện khác
import time # dùng đo thời gian chạy

def main():
    new_game = GUI.RushHourUI()
    new_game.run()

if __name__ == "__main__":
    main()
