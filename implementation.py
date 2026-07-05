import numpy as np
import torch
import torch.nn as nn
import torch.optim as optim

class OptimalTrading:
    def __init__(self, signal_threshold, trading_speed, cost_function):
        """
        Initialize the OptimalTrading class.

        Args:
            signal_threshold (float): The threshold for the trading signal.
            trading_speed (float): The trading speed parameter.
            cost_function (callable): A cost function to evaluate trading performance.
        """
        self.signal_threshold = signal_threshold
        self.trading_speed = trading_speed
        self.cost_function = cost_function

    def simulate_inventory(self, signal, time_horizon, dt):
        """
        Simulate the inventory dynamics based on the signal and trading speed.

        Args:
            signal (torch.Tensor): The input signal over time.
            time_horizon (float): The total time horizon for the simulation.
            dt (float): The time step for the simulation.

        Returns:
            torch.Tensor: The inventory levels over time.
        """
        num_steps = int(time_horizon / dt)
        inventory = torch.zeros(num_steps)
        for t in range(1, num_steps):
            if signal[t] > self.signal_threshold:
                inventory[t] = inventory[t - 1] + self.trading_speed * dt
            else:
                inventory[t] = inventory[t - 1]
        return inventory

    def optimize_threshold(self, signal, time_horizon, dt, learning_rate=0.01, epochs=100):
        """
        Optimize the signal threshold to minimize the cost function.

        Args:
            signal (torch.Tensor): The input signal over time.
            time_horizon (float): The total time horizon for the simulation.
            dt (float): The time step for the simulation.
            learning_rate (float): The learning rate for optimization.
            epochs (int): The number of optimization epochs.

        Returns:
            float: The optimized signal threshold.
        """
        signal_threshold = torch.tensor(self.signal_threshold, requires_grad=True)
        optimizer = optim.Adam([signal_threshold], lr=learning_rate)

        for epoch in range(epochs):
            optimizer.zero_grad()
            inventory = self.simulate_inventory(signal, time_horizon, dt)
            cost = self.cost_function(inventory)
            cost.backward()
            optimizer.step()

            # Clamp the threshold to ensure it remains within a reasonable range
            signal_threshold.data.clamp_(0, 1)

        self.signal_threshold = signal_threshold.item()
        return self.signal_threshold

def example_cost_function(inventory):
    """
    Example cost function: minimize the variance of the inventory.

    Args:
        inventory (torch.Tensor): The inventory levels over time.

    Returns:
        torch.Tensor: The computed cost.
    """
    return torch.var(inventory)

if __name__ == '__main__':
    # Parameters
    signal_threshold = 0.5
    trading_speed = 1.0
    time_horizon = 10.0
    dt = 0.1
    learning_rate = 0.01
    epochs = 100

    # Generate a dummy signal
    np.random.seed(42)
    signal = torch.tensor(np.random.rand(int(time_horizon / dt)), dtype=torch.float32)

    # Initialize the OptimalTrading class
    trading_model = OptimalTrading(signal_threshold, trading_speed, example_cost_function)

    # Simulate inventory before optimization
    initial_inventory = trading_model.simulate_inventory(signal, time_horizon, dt)
    print("Initial Inventory:", initial_inventory)

    # Optimize the signal threshold
    optimized_threshold = trading_model.optimize_threshold(signal, time_horizon, dt, learning_rate, epochs)
    print("Optimized Signal Threshold:", optimized_threshold)

    # Simulate inventory after optimization
    optimized_inventory = trading_model.simulate_inventory(signal, time_horizon, dt)
    print("Optimized Inventory:", optimized_inventory)