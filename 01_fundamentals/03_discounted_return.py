"""
Lesson 03: Discounted Return

给上一课的每一步计算折扣回报。

Core Concepts:
    - Reward
    - Return
    - Discount Factor
"""

if __name__ == '__main__':
    rewards = [-0.1, -0.1, -0.1, 1.0]
    
    for gamma in [0.0, 0.9, 1.0]:
        returns = []
        g = 0
        
        for reward in reversed(rewards):
            g = reward + gamma * g 
            returns.append(round(g, 4))

        print(gamma, returns[::-1])

