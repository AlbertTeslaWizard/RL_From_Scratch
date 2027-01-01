"""
Lesson 01: Policy Network

让不同问题学会调用不同工具。

Core Concepts:
    - Contextual Bandit
    - Logits
    - Categorical
"""

import torch 
from torch import nn, optim 
from torch.distributions import Categorical

if __name__ == '__main__':
    torch.set_num_threads(1)
    torch.manual_seed(19970215)

    states = torch.eye(2)
    rates = torch.tensor([[0.9, 0.2], [0.1, 0.8]])
    model = nn.Linear(2, 2)

    optimizer = torch.optim.AdamW(model.parameters(), lr = 0.05)
    episodes = 100

    for _ in range(episodes):
        policy = Categorical(logits = model(states))
        actions = policy.sample((32,))
        rewards = torch.bernoulli(rates[torch.arange(2), actions])

        loss = -(policy.log_prob(actions) * rewards).mean()

        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

    print(model(states).softmax(-1).detach())
