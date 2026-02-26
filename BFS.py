from game import *

def BFS(state: Game) -> tuple[list[tuple], int]:
    solution = [] # chuỗi action từ trạng thái bắt đầu đến trạng thái goal
    num_of_expanded_nodes = 0
    # code
    visited = set()
    queue = []
    actions = state.get_actions()
    for action in actions:
        queue.append((state, solution, action))
    while queue:
        current_state, current_solution, current_action = queue.pop(0)
        num_of_expanded_nodes += 1
        new_state = current_state.do_action(current_action, in_place=False)
        if new_state.is_goal():
            current_solution.append(current_action)
            return current_solution, num_of_expanded_nodes
        if new_state not in visited:
            visited.add(new_state)
            new_actions = new_state.get_actions()
            for action in new_actions:
                new_solution = current_solution + [current_action]
                queue.append((new_state, new_solution, action))
    return solution, num_of_expanded_nodes

def test():
    car0 = Car(0, 2, 2, HORIZONTAL)
    car1 = Car(2, 0, 3, VERTICAL)
    car2 = Car(5, 1, 2, VERTICAL)
    car3 = Car(1, 3, 2, VERTICAL)
    car4 = Car(2, 4, 2, HORIZONTAL)
    car5 = Car(4, 3, 3, VERTICAL)
    state = Game([car0, car1, car2, car3, car4, car5])

    solution, num_of_expanded_nodes = BFS(state)
    print(solution, num_of_expanded_nodes)

if __name__ == "__main__":
    test()