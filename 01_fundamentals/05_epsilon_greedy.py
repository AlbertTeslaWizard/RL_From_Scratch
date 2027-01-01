"""
Lesson 05: Epsilon Greedy

通过增量均值估算每个工具的成功率。

Core Concepts:
    - Exploration
    - Exploitation
    - Sample Mean
"""

import random 
if __name__ == '__main__':
    random.seed(19970215)
    rates = [0.2, 0.5, 0.8]

    Q = [0.0] * 3 
    counts = [0] * 3
    epsilon = 0.1 
    episodes = 5000

    for _ in range(episodes):
        if random.random() < epsilon:
            action = random.randrange(3)
        else:
            action = max(range(3), key= lambda i: Q[i])

        reward = int(random.random() < rates[action])
        counts[action] += 1

        # 本质是 Q-Learning 公式 Q(s,a) += α * (r + γ * max Q(s',a') - Q(s,a)) 的特例：
        
        # 1. 无状态转移(单步结束): 去掉 s 且 γ = 0，目标值简化为即时奖励 r
        
        # 2. 动态学习率 α = 1 / N(a): 等价于求历史算术平均，适合【平稳环境】(rates 固定)，最终精确收敛
        
        Q[action] += (reward - Q[action]) / counts[action]

    print("counts", counts, "estimated rates", Q)


