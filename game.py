HORIZONTAL = 0
VERTICAL = 1

class Car:
    def __init__(self, x_head: int, y_head: int, length: int, orientation: int):
        # nếu xe nằm ngang, head sẽ nằm bên phải, nếu xe nằm dọc, head nằm ở trên
        self.x_head = x_head
        self.y_head = y_head
        self.length = length
        self.orientation = orientation

    def copy(self):
        return Car(self.x_head, self.y_head, self.length, self.orientation)

    def __getitem__(self, index):
        if index == 0:
            return self.x_head
        if index == 1:
            return self.y_head

    def __setitem__(self, index, value):
        if index == 0:
            self.x_head = value
        elif index == 1:
            self.y_head = value

class Game:
    def __init__(self, state: list[Car] = []):
        self.cars = state
        # 3 cái này dùng cho A*
        self.g = 0
        self.f = 0
        self.best_path = [] # lưu lại chuỗi action từ trạng thái bắt đầu đến trạng thái này

    # bảng nhị phân, ô nào có xe đè lên thì hiện 1, trống thì hiện 0
    def get_bin_board(self):
        board = [[0 for j in range(6)] for i in range(6)]
        for car in self.cars:
            if car.orientation is HORIZONTAL:
                for x in range(car.x_head, car.x_head + car.length):
                    board[car.y_head][x] = 1
            else:
                for y in range(car.y_head, car.y_head + car.length):
                    board[y][car.x_head] = 1
        return board
    
    # bảng xe, ô nào có xe đè lên thì hiện car_id của xe đó, ô nào trống hiện -1
    def get_board(self):
        board = [[-1 for j in range(6)] for i in range(6)]
        for car_id, car in enumerate(self.cars):
            if car.orientation is HORIZONTAL:
                for x in range(car.x_head, car.x_head + car.length):
                    board[car.y_head][x] = car_id
            else:
                for y in range(car.y_head, car.y_head + car.length):
                    board[y][car.x_head] = car_id
        return board

    def __eq__(self, other):
        if not isinstance(other, Game):
            return NotImplemented
        return self.get_board() == other.get_board()

    def __hash__(self):
        return hash(tuple(tuple(row) for row in self.get_board()))

    def get_actions(self):
        board = self.get_bin_board()
        actions = []
        for car_id, car in enumerate(self.cars):
            if car.orientation is HORIZONTAL:
                for x_move in range(-1, -1 - car.x_head, -1):
                    if (board[car.y_head][car.x_head + x_move] == 1):
                        break
                    actions.append((car_id, x_move))
                for x_move in range(1, 7 - car.x_head - car.length):
                    if (board[car.y_head][car.x_head + car.length + x_move - 1] == 1):
                        break
                    actions.append((car_id, x_move))
            else:
                for y_move in range(-1, -1 - car.y_head, -1):
                    if (board[car.y_head + y_move][car.x_head] == 1):
                        break
                    actions.append((car_id, y_move))
                for y_move in range(1, 7 - car.y_head - car.length):
                    if (board[car.y_head + car.length + y_move - 1][car.x_head] == 1):
                        break
                    actions.append((car_id, y_move))
        return actions

    def do_action(self, action: tuple, in_place: bool = False):
        car_id, move = action
        orientation = self.cars[car_id].orientation

        if in_place:
            self.cars[car_id][orientation] += move
        else:
            new_cars = [car.copy() for car in self.cars]
            new_state = Game(new_cars)
            new_state.cars[car_id][orientation] += move
            return new_state

    def undo_action(self, action: tuple, in_place: bool = False):
        car_id, move = action
        orientation = self.cars[car_id].orientation

        if in_place:
            self.cars[car_id][orientation] -= move
        else:
            new_cars = [car.copy() for car in self.cars]
            new_state = Game(new_cars)
            new_state.cars[car_id][orientation] -= move
            return new_state

    def is_goal(self):
        return self.cars[0].x_head == 4
    
    def heuristic(self):
        board = self.get_board()
        blocking_cars = [] # chứa các tuple (a,b,c) trong đó a là car_id của xe chắn đường, b là car_id của xe mà nó chắn,
                           # c là cost để sau cùng nó né ra được, bằng 1 + min(cost(xe chắn nó))
        for x in range(self.cars[0].x_head + 2, 6):
            if board[2][x] > -1:
                blocking_cars.append((board[2][x], 2))

        return len(blocking_cars) + 1
