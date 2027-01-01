"""
Lesson 01: REINFORCE for Multi-Armed Bandits

使用 REINFORCE 策略梯度算法解决多臂老虎机问题，
通过与环境交互学习最优的工具选择策略。

Core Concepts:
    - Multi-Armed Bandit (MAB)
    - Policy
    - Action & Reward
    - Exploration & Exploitation
    - Policy Gradient
    - REINFORCE
"""

import torch 
import torch.nn as nn 
from torch.distributions import Categorical

if __name__ == '__main__':
    torch.manual_seed(42)

    # 1.环境中三个工具的真实成功率
    rates = torch.tensor([0.2, 0.5, 0.8])

    # 2. 初始化可学习参数
    logits = nn.Parameter(torch.zeros(3))

    optimizer = torch.optim.SGD(
        [logits],
        lr = 0.3
    )

    for step in range(201):
        # 根据当前参数构建策略分布
        policy = Categorical(logits=logits)

        if step % 20 == 0:
            print(f"Step {step}:", policy.probs.detach())

        if step == 200:
            break

        # 根据策略采样 32 个动作
        actions = policy.sample((32,))

        # 环境返回奖励
        rewards = torch.bernoulli(rates[actions]) + 10
        
        advantages = rewards - rewards.mean()

        # 获取动作对应的对数概率
        log_probs = policy.log_prob(actions)

        # 计算策略梯度损失
        loss = -(log_probs * advantages).mean()

        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
