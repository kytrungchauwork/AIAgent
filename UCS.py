from game import *

def UCS(state: Game) -> tuple[list[tuple], int]:
    solution = [] # chuỗi action từ trạng thái bắt đầu đến trạng thái goal
    num_of_expanded_nodes = 0
    # code
    queue_cost = {}
    visited = set()
    last_cost = dict()
    queue = []
    actions = state.get_actions()
    for action in actions:
        tmp = state.do_action(action, in_place=False)
        car_length = state.cars[action[0]].length
        queue.append((car_length, tmp, [action], action))
        board = tmp.get_board()
        for row in board:
            print(row)
        print(action)
        print(solution)
        print("====================================")
    while queue:
        # sort_queue(queue)
        queue.sort(key=lambda x: x[0])
        cost, current_state, current_solution, current_action = queue.pop(0)
        queue_cost.pop(current_state, None)
        board = current_state.get_board()
        for row in board:
            print(row)
        print(current_action)
        print(current_solution)
        print("Cost: ",cost)
        print("====================================")
        if current_state in visited:
            continue
        visited.add(current_state)
        num_of_expanded_nodes +=1
        if current_state.is_goal():
            return current_solution, num_of_expanded_nodes
        new_actions = current_state.get_actions()
        for action in new_actions:
            new_state = current_state.do_action(action, in_place=False)
            if new_state not in visited:
                car_length = current_state.cars[action[0]].length
                new_solution = current_solution + [action]
                new_cost = cost + car_length
                if (new_state not in last_cost or new_cost < last_cost[new_state]) and (new_state not in queue_cost or new_cost < queue_cost[new_state]):
                    last_cost[new_state] = new_cost
                    queue.append((new_cost, new_state, new_solution, action))
                    queue_cost[new_state] = new_cost
    return solution, num_of_expanded_nodes

def sort_queue(queue):
    for i in range(len(queue)):
        for j in range(len(queue) - i - 1):
            if queue[j][0] > queue[j + 1][0]:
                queue[j], queue[j + 1] = queue[j + 1], queue[j]

def test():
    car0 = Car(0, 2, 2, HORIZONTAL)
    car1 = Car(3, 0, 3, VERTICAL)
    state = Game([car0, car1])

    solution, num_of_expanded_nodes = UCS(state)
    print(solution, num_of_expanded_nodes)

if __name__ == "__main__":
    test()
