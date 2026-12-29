import cProfile
import pstats
import time


profiler = cProfile.Profile()



def slow_a():
    time.sleep(1)

def slow_b():
    time.sleep(2)

def main():
    slow_a()
    slow_b()




if __name__ == "__main__":
    profiler.enable()
    main()
    profiler.disable()
    stats = pstats.Stats(profiler).sort_stats("cumtime")
    stats.print_stats()
    


