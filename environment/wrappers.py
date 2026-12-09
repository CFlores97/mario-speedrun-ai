'''
Transformar observaciones, calcular velocidades, normalizar datos y posteriormente modificar recompensas
'''

import gymnasium as gym
import numpy as np
from gymnasium import spaces

# Herencia de gym.Wrapper
class MarioStateWrapper(gym.Wrapper):
    def __init__(self, env):
        super().__init__(env)
        self.previous_x = None
        self.previous_y = None
        self.scale_factors = np.array([3000, 256, 10, 10, 400, 2], dtype=np.float32)
        self.status_mapping = {"small": 0, "tall": 1, "fireball": 2}
        self.observation_space = spaces.Box(low=-np.inf, high=np.inf, shape=(6,), dtype=np.float32)


    def build_observation(self, info):
        current_x = info["x_pos"]
        current_y = info["y_pos"]
        time = info["time"]
        status = info["status"]

        # calculo de velocidades
        current_x = info["x_pos"]
        current_y = info["y_pos"]
        
        if self.previous_x is not None and self.previous_y is not None:
            velocity_x = current_x - self.previous_x
            velocity_y = current_y - self.previous_y
        else:
            velocity_x = 0
            velocity_y = 0
        
        self.previous_x = current_x
        self.previous_y = current_y

        num_status = self.status_mapping.get(status)

        observation_vector = np.array([current_x, current_y, velocity_x, velocity_y, time, num_status], dtype=np.float32)
        return observation_vector / self.scale_factors


    def reset(self, seed=None, options=None):
        state, info = self.env.reset(seed=seed, options=options)
        
        self.previous_x = None
        self.previous_y = None

        normalized_vector = self.build_observation(info=info)

        return normalized_vector, info

    def step(self, action):
        state, reward, terminated, truncated, info = self.env.step(action)

        normalized_vector = self.build_observation(info)

        return normalized_vector, reward, terminated, truncated, info
