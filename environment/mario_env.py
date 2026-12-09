'''
Crear y configurar el entorno de Mario
'''

import gymnasium as gym
import gym_super_mario_bros
from nes_py.wrappers import JoypadSpace
from gym_super_mario_bros.actions import SIMPLE_MOVEMENT
from environment.wrappers import MarioStateWrapper

def create_env(render_mode=None):
    env = gym.make('SuperMarioBros-1-1-v0', render_mode=render_mode)
    env = JoypadSpace(env, SIMPLE_MOVEMENT)
    env = MarioStateWrapper(env=env)
    
    return env

