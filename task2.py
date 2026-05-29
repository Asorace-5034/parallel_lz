import multiprocessing
import random

def monte_carlo(n):
    inside = 0
    for _ in range(n):
        x, y = random.random(), random.random()
        if x*x + y*y <= 1:
            inside += 1
    return inside

def process_worker(points, queue_for_results):
    result_inside = monte_carlo(points)
    queue_for_results.put(result_inside)


class MonteCarloPi:
    def __init__(self, total_points=200000, num_processes=4):
        self.total_points = total_points
        self.num_processes = num_processes

    def calculate(self):
        print(f"Расчет пи на {self.num_processes} процессах ")
        
        points_per_proc = int(self.total_points / self.num_processes)
        my_queue = multiprocessing.Queue()
        process_list = []

        for i in range(self.num_processes):
            p = multiprocessing.Process(
                target=process_worker, 
                args=(points_per_proc, my_queue)
            )
            process_list.append(p)
            p.start()
            print(f"Процесс {i+1} запущен")

        all_inside_points = 0
        for i in range(self.num_processes):
            points_from_proc = my_queue.get()
            all_inside_points = all_inside_points + points_from_proc
            print(f"Данные: {points_from_proc} точек в круге")

        for p in process_list:
            p.join()

        real_total = points_per_proc * self.num_processes
        my_pi = 4 * all_inside_points / real_total
        
        print("Результат:", real_total, all_inside_points, my_pi)