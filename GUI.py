from game import *
import pygame as pg
from BFS import BFS
from DFS import DLS, IDS
from UCS import UCS
from A_star import A_star
import tracemalloc
import time

cell_size = 80
grid_size = 6
width = cell_size*grid_size + 200
height = cell_size*grid_size + 300
car_color_list = [(255, 0, 0), (0, 0, 255), (255, 165, 0), (0, 255, 255), (128, 0, 128), (0, 255, 0), (255, 192, 203), (128, 128, 128)]

class Button:
    def __init__(self, text, pos, size=(100, 40), bg=(220, 220, 220), fg=(0, 0, 0)):
        self.text = text
        self.rect = pg.Rect(0, 0, *size)
        self.rect.center = pos
        self.bg = bg
        self.fg = fg
        self.font = pg.font.SysFont("arial", 22)
        self.highlighted = False

    def draw(self, screen):
        if self.rect.collidepoint(pg.mouse.get_pos()):
            self.highlighted = True
        else: self.highlighted = False

        if self.highlighted == True:
            color = (100,200,255)
        else: color = self.bg
        pg.draw.rect(screen, color, self.rect)
        pg.draw.rect(screen, (0, 0, 0), self.rect, 2)
        text_surface = self.font.render(self.text, True, self.fg)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)

    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)

class RushHourUI:
    def __init__(self):
        pg.init()
        self.screen = pg.display.set_mode((width, height))
        pg.display.set_caption("Rush Hour Solving")
        self.clock = pg.time.Clock()
        self.font = pg.font.SysFont("arial", 20)
        self.time = 0
        self.memory = 0  
        self.num_of_expanded_nodes = 0      
        self.running = True
        self.car_images = {
            "result": pg.transform.scale(pg.image.load("Car_picture/result_car.png"), (cell_size*2, cell_size)),
            "2_hor": pg.transform.scale(pg.image.load("Car_picture/xe2_hor.png"), (cell_size*2, cell_size)),
            "2_ver": pg.transform.scale(pg.image.load("Car_picture/xe2_ver.png"), (cell_size, cell_size*2)),
            "3_hor": pg.transform.scale(pg.image.load("Car_picture/xe3_hor.png"), (cell_size*3, cell_size)),
            "3_ver": pg.transform.scale(pg.image.load("Car_picture/xe3_ver.png"), (cell_size, cell_size*3))
        }
        self.state = "menu"
        self.level_list = []
        self.level_buttons = []
        for i in range(11):
            level_map = self.get_level_map(i)
            self.level_list.append(level_map)
            text = f"Level {i+1}"
            pos = (width // 2, 150 + i*60)
            button = Button(text,pos)
            self.level_buttons.append(button)
        self.back_button = Button("Back", (80, height - 200))
        self.current_level = 0
        self.game = Game(self.get_level_map(self.current_level))
        self.path = []
        self.step = 0
        self.playing = False
        self.control_action = None
        y_offset = height - 60
        self.control_buttons = [Button("Reset", (120, y_offset)), Button("Solve", (240, y_offset)), Button("Pause", (360, y_offset)), Button("Resume", (480, y_offset))]
        self.algorithm_buttons = [Button("BFS", (120, height - 120)), Button("DFS", (240, height - 120)), Button("UCS", (360, height - 120)), Button("A*", (480, height - 120))]
        self.selected_alg = "UCS"
        self.status = "Not beginning"

    def get_level_map(self,level):
        if level == 0:
            car0 = Car(2, 2, 2, HORIZONTAL)
            car1 = Car(4, 0, 3, VERTICAL)
            car2 = Car(3, 3, 2, VERTICAL)
            car3 = Car(4, 4, 2, HORIZONTAL)
            return [car0,car1,car2,car3]
        elif level == 1:
            car0 = Car(0, 2, 2, HORIZONTAL)
            car1 = Car(0, 0, 2, VERTICAL)
            car2 = Car(5, 0, 3, VERTICAL)
            car3 = Car(4, 3, 2, HORIZONTAL)
            car4 = Car(2, 4, 2, VERTICAL)
            car5 = Car(3, 5, 3, HORIZONTAL)
            return [car0,car1,car2,car3,car4,car5]
        elif level == 2:
            car0 = Car(0, 2, 2, HORIZONTAL)
            car1 = Car(2, 0, 3, VERTICAL)
            car2 = Car(5, 1, 2, VERTICAL)
            car3 = Car(1, 3, 2, VERTICAL)
            car4 = Car(2, 4, 2, HORIZONTAL)
            car5 = Car(4, 3, 3, VERTICAL)
            return [car0,car1,car2,car3,car4,car5]
        elif level == 3:
            car0 = Car(0, 2, 2, HORIZONTAL)
            car1 = Car(2, 1, 2, VERTICAL)
            car2 = Car(2, 0, 3, HORIZONTAL)
            car3 = Car(5, 0, 3, VERTICAL)
            car4 = Car(2, 4, 2, HORIZONTAL)
            car5 = Car(4, 4, 2, HORIZONTAL)
            return [car0,car1,car2,car3,car4,car5]
        elif level == 4 :
            car0 = Car(0, 2, 2, HORIZONTAL)
            car1 = Car(2, 0, 3, VERTICAL)
            car2 = Car(0, 4, 2, VERTICAL)
            car3 = Car(1, 4, 2, HORIZONTAL)
            car4 = Car(4, 3, 3, VERTICAL)
            return [car0,car1,car2,car3,car4]
        elif level == 5 :
            car0 = Car( 2, 2,2, HORIZONTAL)  
            car1 = Car(2, 1,2, HORIZONTAL)
            car2 = Car( 2, 3, 2,VERTICAL)
            car3 = Car(3, 4, 2, VERTICAL)
            car4 = Car(4, 0, 2, VERTICAL)
            car5 = Car(4, 2, 2, VERTICAL)  
            car6 = Car(4, 4, 2, HORIZONTAL)
            car7 = Car(5, 0, 3, VERTICAL)
            return [car0, car1, car2, car3, car4, car5, car6, car7]   
        elif level == 6 :
            car0 = Car( 0, 2,2, HORIZONTAL)  
            car1 = Car( 0, 5,3, HORIZONTAL)
            car2 = Car( 2, 0, 2,VERTICAL)
            car3 = Car(2, 2, 3, VERTICAL)
            car4 = Car(5, 3, 3, VERTICAL)
            return [car0, car1, car2, car3, car4]
        elif level == 7 :
            car0 = Car( 0, 2,2, HORIZONTAL)  
            car1 = Car( 0, 4,2, VERTICAL)
            car2 = Car( 1, 4, 3, HORIZONTAL)
            car3 = Car(3, 0, 2, VERTICAL)
            car4 = Car(3, 2, 2, VERTICAL)
            car5 = Car( 4, 0, 2, HORIZONTAL)
            car6 = Car( 4, 2, 2, VERTICAL)
            car7 = Car( 4, 4, 2, VERTICAL)
            car8 = Car( 5, 1, 3, VERTICAL)
            return [car0, car1, car2, car3, car4, car5, car6, car7, car8]   
        elif level == 8:
            car0 = Car( 0, 2,2, HORIZONTAL)  
            car1 = Car( 0, 4,2, VERTICAL)
            car2 = Car( 1, 5, 3, HORIZONTAL)
            car3 = Car(2, 0, 3, HORIZONTAL)
            car4 = Car(2, 2, 3, VERTICAL)
            car5 = Car( 4, 3, 2, HORIZONTAL)
            car6 = Car( 4, 4, 2, VERTICAL)
            car7 = Car( 5, 0, 3, VERTICAL)
            return [car0, car1, car2, car3, car4, car5, car6, car7]   
        elif level == 9:
            car0 = Car( 2, 2,2, HORIZONTAL)  
            car1 = Car( 0, 3,2, HORIZONTAL)
            car2 = Car( 1, 0, 2, HORIZONTAL)
            car3 = Car(1, 1, 2, VERTICAL)
            car4 = Car(2, 3, 2, VERTICAL)
            car5 = Car( 3, 0, 2, VERTICAL)
            car6 = Car( 4, 0, 2, HORIZONTAL)
            car7 = Car( 4, 1, 2, VERTICAL)
            car8 = Car( 4, 3, 3, VERTICAL)
            car9 = Car( 5, 1, 3, VERTICAL)
            return [car0, car1, car2, car3, car4, car5, car6, car7, car8, car9]   
        elif level == 10:
            car0 = Car( 2, 2,2, HORIZONTAL)  
            car1 = Car( 0, 0,2, HORIZONTAL)
            car2 = Car( 0, 4, 2, HORIZONTAL)
            car3 = Car(2, 0, 2, VERTICAL)
            car4 = Car(2, 4, 3, HORIZONTAL)
            car5 = Car( 4, 0, 2, HORIZONTAL)
            car6 = Car( 4, 2, 2, VERTICAL)
            car7 = Car( 5, 4, 2, VERTICAL)
            return [car0, car1, car2, car3, car4, car5, car6, car7]   
        else: return []

    # def draw_board(self):
    #     for i in range(grid_size):
    #         for j in range(grid_size):
    #             cell = pg.Rect(j*cell_size, i*cell_size, cell_size, cell_size)
    #             pg.draw.rect(self.screen, (220, 220, 220), cell, 1)
    #     able_to_win_cell = pg.Rect(5*cell_size, 2*cell_size, cell_size, cell_size)
    #     pg.draw.rect(self.screen, (0, 255, 0), able_to_win_cell, 3)
    
    def draw_board(self):
        road_color = (200, 200, 200)  
        line_color = (255, 255, 255) 
        border_color = (0, 0, 0)
        for i in range(grid_size):
            for j in range(grid_size):
                x = j *cell_size
                y = i*cell_size
                cell_rect = pg.Rect(x,y,cell_size,cell_size)
                pg.draw.rect(self.screen, road_color, cell_rect)
                pg.draw.rect(self.screen, border_color, cell_rect, 1)
        y_out = 2*cell_size
        x_out = 5*cell_size
        out_rect = pg.Rect(6*cell_size, y_out, cell_size*2, cell_size)
        pg.draw.rect(self.screen, road_color, out_rect)
        pg.draw.rect(self.screen, border_color, out_rect, 1)
        for k in range(5):
            line_width = 20
            gap = 20
            line_x = 6 * cell_size + k * (line_width + gap)
            line_y = y_out + cell_size // 2 - 2
            line_rect = pg.Rect(line_x, line_y, line_width, 4)
            pg.draw.rect(self.screen, line_color, line_rect)



    #def draw_car(self):
    #     for i, car in enumerate(self.game.cars):
    #         color = car_color_list[i % len(car_color_list)]
    #         if car.orientation == HORIZONTAL:
    #             x_start = car.x_head
    #             rect = pg.Rect(x_start*cell_size, car.y_head*cell_size, car.length*cell_size, cell_size)
    #         else:
    #             y_start = car.y_head
    #             rect = pg.Rect(car.x_head*cell_size, y_start*cell_size, cell_size, car.length*cell_size)
    #         pg.draw.rect(self.screen, color, rect)
    #         pg.draw.rect(self.screen, (0, 0, 0), rect, 2)
    
    def draw_car(self):
        for i, car in enumerate(self.game.cars):
            x = car.x_head*cell_size
            y = car.y_head*cell_size
            if i == 0:
                image = self.car_images["result"]
            else:
                if car.orientation == HORIZONTAL:
                    tmp = "hor"  
                else: tmp = "ver"
                key = str(car.length) + "_" + tmp
                image = self.car_images.get(key)
            if image:
                self.screen.blit(image, (x, y))
            else:
                color = car_color_list[i % len(car_color_list)]
                if car.orientation == HORIZONTAL:
                    rect = pg.Rect(x, y, car.length*cell_size, cell_size)
                else: rect = pg.Rect(x, y, cell_size, car.length*cell_size)
                pg.draw.rect(self.screen, color, rect)
                pg.draw.rect(self.screen, (0, 0, 0), rect, 2)

    def draw_UI(self):
        status = self.status
        cost = 0
        try:
            cost = 0
            for action in self.path[:self.step]:
                car_id = action[0]
                cost += self.game.cars[car_id].length
        except Exception as e:
            print("Error calculating cost:", e)
            cost = 0
        text_x = grid_size * cell_size + 20
        text_y = 400
        line_spacing = 30
        for i in range(7):
            y = text_y + i * line_spacing
            if i == 0:
                label = "Algorithm: "
                label_surface = self.font.render(label, True, (0, 0, 0))
                bold_font = pg.font.SysFont("arial", 20, bold=True)
                value_surface = bold_font.render(self.selected_alg, True, (255, 0, 0))
                self.screen.blit(label_surface, (text_x, y))
                self.screen.blit(value_surface, (text_x + label_surface.get_width(), y))
            else:
                texts = [f"Status: {status}", f"Step: {self.step}/{len(self.path)}", f"Total Cost: {cost}",f"Expanded Nodes: {self.num_of_expanded_nodes}", f"Time: {self.time:.4f} s", f"Memory: {self.memory:.2f} KB"]
                text_surface = self.font.render(texts[i - 1], True, (0, 0, 0))
                self.screen.blit(text_surface, (text_x, y))
        for button in self.algorithm_buttons:
            button.highlighted = (button.text == self.selected_alg)
            button.draw(self.screen)
        for button in self.control_buttons:
            button.highlighted = (button.text == self.control_action)
            button.draw(self.screen)
    
    def draw_menu(self):
        title = self.font.render("Select a Level", True, (0, 0, 0))
        self.screen.blit(title,(width//2 - title.get_width()//2,60))
        for button in self.level_buttons:
            button.draw(self.screen)
    
    def solve(self):
        cars_copy = []
        for car in self.default_map:
            new_car = Car(car.x_head, car.y_head, car.length, car.orientation)
            cars_copy.append(new_car)
        start = Game(cars_copy)
        self.status = "In Progress..."
        try:
            tracemalloc.start()
            start_time = time.time()
            if self.selected_alg == "BFS":
                self.path, self.num_of_expanded_nodes = BFS(start)
            elif self.selected_alg == "DFS":
                self.path, self.num_of_expanded_nodes = DFS(start)
            elif self.selected_alg == "UCS":
                self.path, self.num_of_expanded_nodes = UCS(start)
            elif self.selected_alg == "A*":
                self.path, self.num_of_expanded_nodes = A_star(start)
            else: self.path = []
            self.step = 0
            self.playing = True
            end_time = time.time()
            current_memory, peak_memory = tracemalloc.get_traced_memory()
            tracemalloc.stop()
            self.time = end_time - start_time
            self.memory = peak_memory / 1024
            if not self.path:
                self.status = "No path found."
            else:
                tmp_game = Game(cars_copy)
                for action in self.path:
                    tmp_game.do_action(action, in_place=True)
                    if tmp_game.is_goal():
                        self.status = "Win!"
                    else: self.status = "In progress..."
        except Exception as e:
            print(f"Error in solving: {e}")
            self.path = []
            self.step = 0
            self.playing = False

    def update_step(self):
        if self.step >= len(self.path):
            return
        action = self.path[self.step]
        car_id, move = action
        car = self.game.cars[car_id]
        print(f"Step {self.step}: moving car {car_id} by {move}")
        axis = car.orientation
        if axis == HORIZONTAL:
            new_pos = car.x_head + move
        else: new_pos = car.y_head + move
        
        if new_pos < 0 or new_pos > grid_size - car.length:
            return
        copied_cars = []
        for car in self.game.cars:
            new_car = Car(car.x_head, car.y_head, car.length, car.orientation)
            copied_cars.append(new_car)
        test_game = Game(copied_cars)        
        test_game.do_action(action, in_place=True)
        board = test_game.get_bin_board()
        if board_overlap_check(board):
            return
        self.game.do_action(action, in_place=True)
        self.step += 1

    def run(self):
        while self.running:
            self.screen.fill((255, 255, 255))
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    self.running = False
                elif event.type == pg.MOUSEBUTTONDOWN:
                    pos = pg.mouse.get_pos()
                    if self.state == "menu":
                        for i, button in enumerate(self.level_buttons):
                            if button.is_clicked(pos):
                                self.default_map = self.get_level_map(i)
                                cars = []
                                for car in self.default_map:
                                    copied_car = Car(car.x_head, car.y_head, car.length, car.orientation)
                                    cars.append(copied_car)
                                self.game = Game(cars)         
                                self.path = []
                                self.step = 0
                                self.playing = False
                                self.state = "game"
                    elif self.state == "game":
                        if self.back_button.is_clicked(pos):
                            self.state = "menu"
                            continue
                        for button in self.control_buttons:
                            if button.is_clicked(pos):
                                self.control_action = button.text
                                if button.text == "Reset":
                                    cars = []
                                    for car in self.default_map:
                                        copied_car = Car(car.x_head, car.y_head, car.length, car.orientation)
                                        cars.append(copied_car)
                                    self.game = Game(cars)                                    
                                    self.path = []
                                    self.step = 0
                                    self.status = "Not beginning"
                                    self.playing = False
                                    self.time = 0
                                    self.memory = 0
                                elif button.text == "Solve":
                                    self.solve()
                                elif button.text == "Pause":
                                    self.playing = False
                                elif button.text == "Resume":
                                    self.playing = True
                        for button in self.algorithm_buttons:
                            if button.is_clicked(pos):
                                self.selected_alg = button.text
            if self.state == "menu":
                self.draw_menu()
            elif self.state == "game":
                self.draw_board()
                self.draw_car()
                self.draw_UI()
                self.back_button.draw(self.screen)
                if self.playing and self.step < len(self.path):
                    pg.time.wait(700)
                    self.update_step()
                elif self.step >= len(self.path):
                    self.playing = False
            pg.display.flip()
            self.clock.tick(60)
        pg.quit()


def board_overlap_check(board):
    for row in board:
        for cell in row:
            if cell > 1:
                return True
    return False
