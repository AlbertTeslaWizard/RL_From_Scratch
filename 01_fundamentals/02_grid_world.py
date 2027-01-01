"""
Lesson 02: Grid World

在 3×3 网格中，从左上角走到右下角。

Core Concepts:
    - State
    - Action
    - Transition
    - Termination
"""
moves = {
    "up": (-1, 0),
    "right": (0, 1),
    "down": (1, 0),
    "left": (0, -1)
}

def step(state, action):
    row, col = state
    dr, dc = moves[action]

    row = min(2, max(0, row + dr))
    col = min(2, max(0, col + dc))

    next_state = (row, col)

    done = next_state == (2, 2)
    reward = 1.0 if done else -0.1

    return next_state, reward, done

if __name__ == '__main__':
    state = (0, 0)
    total = 0
    
    for action in ["right", "right", "down", "down"]:
        state, reward, done = step(state, action)
        total += reward

        print(action, state, reward, done)

        if done:
            break

    print("total", round(total, 3))




