import random 

moves = {
    "up": (-1, 0),
    "down": (1, 0),
    "right": (0, 1),
    "left": (0, -1)
}

actions = list(moves)

def step(state, action):
    row, col = state 
    dr, dc = moves[action]

    next_state = (
        min(2, max(0, row + dr)),
        min(2, max(0, col + dc))
    )

    done = next_state == (2, 2)
    if done:
        reward = 1
    elif next_state == (1, 1):
        reward = -10
    else:
        reward = -0.1

    return next_state, reward, done

# 初始化 Q 表: 9 个格子 * 4 个动作，初始全为 0
Q = {
    (row, col): {action: 0.0 for action in actions} 
    for row in range(3) 
        for col in range(3)
}

alpha = 0.1
gamma = 0.9
epsilon = 0.2

for _ in range(300):
    state, done = (0, 0), False 
    while not done:
        if random.random() < epsilon:
            action = random.choice(actions)
        else:
            action = max(Q[state], key=lambda a: Q[state][a])

        next_state, reward, done = step(state, action)
        
        best_next_q = 0.0 if done else max(Q[next_state].values())
        td_target = reward + gamma * best_next_q
        Q[state][action] += alpha * (td_target - Q[state][action])
        
        state = next_state

state, path, total, done = (0, 0), [], 0.0, False

for _ in range(20):
    if done:
        break 

    action = max(Q[state], key=lambda a: Q[state][a])
    state, reward, done = step(state, action)
    path.append(action)
    total += reward 

print("学到的路径:", path, "| 总分:", round(total, 2))
