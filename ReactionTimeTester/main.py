import random
import time

def reaction_time_game():
    print("Welcome to the Reaction Time Game!")
    input("When you feel ready, press the ENTER button.")

    wait_time = random.randint(2,6)
    time.sleep(wait_time)

    print("NOW! : Press the ENTER button.")
    start_time = time.time()

    input()

    end = time.time()
    reaction_time = end - start_time

    print(f"Reaction time: {reaction_time:.3f} seconds")
    if reaction_time < 0.3:
        print("Wow, you are such a lightning!")
    elif reaction_time < 0.5:
        print("Wow, what a great reflection!")
    else:
        print("Maybe you should more practice.")

def play_multiple_rounds(rounds=5):
    times = []

    for i in range(rounds):
        print(f"\nRound {i+1}")
        input("When you feel ready, press the ENTER button.")

        wait_time = random.uniform(2,6)
        time.sleep(wait_time)

        print("NOW! : Press the ENTER button.")
        start = time.time()
        input()
        end = time.time()

        reaction_time = end - start
        times.append(reaction_time)
        print(f"Reaction time: {reaction_time:.3f} seconds")

    average = sum(times) / len(times)
    print(f"Average reaction time: {average:.3f} seconds")

if __name__ == "__main__":
    play_multiple_rounds(5)



