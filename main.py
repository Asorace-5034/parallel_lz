from task1 import Cons
from task2 import MonteCarloPi
from task3 import Async

if __name__ == "__main__":
    print("Задание 1")
    task1_obj = Cons()
    task1_obj.test()
    
    print("ЗАПУСК ЗАДАНИЯ 2")
    task2 = MonteCarloPi(total_points=200000, num_processes=4)
    task2.calculate()
    
    print("Задание 3")
    task3_obj = Async()
    task3_obj.test()
    
