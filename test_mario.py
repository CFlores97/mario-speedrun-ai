import gymnasium as gym
from nes_py.wrappers import JoypadSpace
import gym_super_mario_bros
from gym_super_mario_bros.actions import SIMPLE_MOVEMENT

env = gym.make('SuperMarioBros-1-1-v0', render_mode='human')
env = JoypadSpace(env, SIMPLE_MOVEMENT)

# Contenido
print(SIMPLE_MOVEMENT)
print(env.action_space)

flag = True
episode = 0
total_reward = 0
for step in range(5000):
    if flag:
            state, info = env.reset(seed=123)
            episode += 1
    #accion aleatoria
    # accion = env.action_space.sample()
    if step <= 40:
          accion = 1
    elif step > 40 and step <= 80:
          accion = 2
    elif step > 80: 
          accion = 1
          
    state, reward, terminated, truncated, info = env.step(accion)
    total_reward += reward
    
    # Datos principales del vector de entrada
    # print(f'Informacion de info: \nx_pos: {info["x_pos"]}\ny_pos {info["y_pos"]}\n time: {info["time"]}\n status: {info["status"]}')
    flag = terminated or truncated
    print(f'Episodio: {episode}\nPosicion final: {info["x_pos"]}\nRecompensa total: {total_reward}\nMeta alcanzada: {info["flag_get"]}')
    env.render()


env.close()