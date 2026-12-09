from gym_super_mario_bros.actions import SIMPLE_MOVEMENT

from environment.mario_env import create_env

env = create_env("human")

# Contenido
print(SIMPLE_MOVEMENT)
print(env.action_space)

flag = True
episode = 0
total_reward = 0

for step in range(200):
    if flag:
            state, info = env.reset()
            print(f"vector incial: {state}")
            total_reward = 0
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
    print(state)
    print(state.shape)
    print(state.dtype)
    print(env.observation_space.contains(state))
    total_reward += reward
    flag = terminated or truncated
    
    #print(f'Episodio: {episode}\nPosicion final: {info["x_pos"]}\nRecompensa total: {total_reward}\nMeta alcanzada: {info["flag_get"]}')
    env.render()


env.close()