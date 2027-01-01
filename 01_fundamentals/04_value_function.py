"""
Lesson 04: Value Function

用已知转移计算一个状态的价值和动作优势。

Core Concepts:
    - V
    - Q
    - Advantage
"""

if __name__ == '__main__':
    gamma = 0.9
    p_search = 0.5
    policy = [1 - p_search, p_search]

    Q = [0.6, -0.1 + gamma * 1.0]
    V = sum(p * q for p, q in zip(policy, Q))
    Advantages = [q - V for q in Q]

    print("Q, V, A", Q, V, Advantages)
    assert abs(sum(p * a for p, a in zip(policy, Advantages))) < 1e-8
