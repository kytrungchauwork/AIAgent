

from game import *
import collections

def DLS(initial_state: Game, depth_limit: int) -> tuple[list[tuple], int]:
    num_of_expanded_nodes = 0
    
    stack = [(initial_state, [])]
    visited = {initial_state: 0}

    while stack:
        current_state, path = stack.pop()
        num_of_expanded_nodes += 1

        if current_state.is_goal():
            return path, num_of_expanded_nodes
        
        current_depth = len(path)
        if current_depth >= depth_limit:
            continue

        for action in reversed(current_state.get_actions()):
            next_state = current_state.do_action(action,in_place=False)
            next_depth = current_depth + 1
            if next_state not in visited or next_depth < visited[next_state]:
                visited[next_state] = next_depth
                new_path = path + [action]
                stack.append((next_state, new_path))
                
    return [], num_of_expanded_nodes

def IDS(initial_state: Game, max_depth: int = 20) -> tuple[list[tuple], int]:

    total_expanded_nodes = 0
    for depth in range(max_depth + 1):
        solution, num_expanded = DLS(initial_state, depth)
        total_expanded_nodes += num_expanded
        if solution:
            return solution, total_expanded_nodes
    
    return [], total_expanded_nodes


def test():
    # Dữ liệu test của bạn
    car0 = Car( 2, 2,2, HORIZONTAL)  
    car1 = Car( 0, 0,2, HORIZONTAL)
    car2 = Car( 0, 4, 2, HORIZONTAL)
    car3 = Car(2, 0, 2, VERTICAL)
    car4 = Car(2, 4, 3, HORIZONTAL)
    car5 = Car( 4, 0, 2, HORIZONTAL)
    car6 = Car( 4, 2, 2, VERTICAL)
    car7 = Car( 5, 4, 2, VERTICAL)
    state = Game([car0, car1, car2, car3, car4, car5, car6, car7])
    # return [car0, car1, car2, car3, car4, car5, car6, car7]  
    
    
    solution, total_expanded_nodes = IDS(state)
    
    print( solution,total_expanded_nodes)

if __name__ == "__main__":
    test()
