from game import *

import heapq

def A_star(state: Game) -> tuple[list[tuple], int]:
    solution = []  # chuỗi action từ trạng thái bắt đầu đến trạng thái goal
    num_of_expanded_nodes = 0
    open_heap = []  # Heap cho open
    counter = 0  # Tie-breaker
    open_set = set()  # Check in open nhanh
    closed_set = set()  # Check in closed nhanh
    g_score = {state: 0}  # Thêm dict g_score
    f_score = {state: state.g + state.heuristic()}  # Dict f_score
    state.f = f_score[state]  # Giữ lưu .f trên state nếu cần
    heapq.heappush(open_heap, (state.f, counter, state))
    open_set.add(state)

    while open_heap:
        f, _, best_state = heapq.heappop(open_heap)
        if f > f_score.get(best_state, float('inf')):  # Skip outdated duplicate
            continue
        open_set.discard(best_state)
        closed_set.add(best_state)
        if best_state.is_goal():
            return best_state.best_path, num_of_expanded_nodes
        num_of_expanded_nodes += 1

        for action in best_state.get_actions():
            new_state = best_state.do_action(action)
            tentative_g = best_state.g + 1
            if tentative_g < g_score.get(new_state, float('inf')):  # Chỉ update nếu g mới tốt hơn
                g_score[new_state] = tentative_g
                h = new_state.heuristic()
                new_state.g = tentative_g  # Lưu g trên state
                new_state.f = tentative_g + h
                f_score[new_state] = new_state.f
                new_state.best_path = best_state.best_path + [action]
                if new_state in closed_set:
                    closed_set.remove(new_state)  # Reopen closed nếu better
                if new_state not in open_set:
                    open_set.add(new_state)
                counter += 1
                heapq.heappush(open_heap, (new_state.f, counter, new_state))  # Push (có thể duplicate)

    return solution, num_of_expanded_nodes

def test():
    # car0 = Car(2, 2, 2, HORIZONTAL)
    # car1 = Car(0, 0, 2, HORIZONTAL)
    # car2 = Car(2, 0, 2, VERTICAL)
    # car3 = Car(4, 0, 2, HORIZONTAL)
    # car4 = Car(4, 2, 2, VERTICAL)
    # car5 = Car(0, 4, 2, HORIZONTAL)
    # car6 = Car(2, 4, 3, HORIZONTAL)
    # car7 = Car(5, 4, 2, VERTICAL)
    # state = Game([car0, car1, car2, car3, car4, car5, car6, car7])
    car0 = Car(0, 2, 2, HORIZONTAL)
    car1 = Car(0, 0, 2, VERTICAL)
    car2 = Car(5, 0, 3, VERTICAL)
    car3 = Car(4, 3, 2, HORIZONTAL)
    car4 = Car(2, 4, 2, VERTICAL)
    car5 = Car(3, 5, 3, HORIZONTAL)
    state = Game([car0, car1, car2, car3, car4, car5])

    solution, num_of_expanded_nodes = A_star(state)
    print(solution, num_of_expanded_nodes)

if __name__ == "__main__":
    test()
