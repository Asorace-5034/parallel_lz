from task1 import ProducerConsumer
from task2 import MonteCarloPi
from task3 import AsyncEventCatch

if __name__ == "__main__":
    print("Задание 1")
    task1_obj = ProducerConsumer()
    task1_obj.test()
    
    print("ЗАПУСК ЗАДАНИЯ 2")
    task2 = MonteCarloPi(total_points=200000, num_processes=4)
    task2.calculate()
    
    print("Задание 3")
    task3_obj = AsyncEventCatch()
    task3_obj.test()
    