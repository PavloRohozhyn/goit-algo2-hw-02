from dataclasses import dataclass
from typing import List, Dict

@dataclass
class PrintJob:
    id: str # унікальний ідентифікатор
    volume: float # об'єм в см³ (> 0)
    priority: int # пріоритет (1, 2 або 3)
    print_time: int # час друку в хвилинах (> 0)

@dataclass
class PrinterConstraints:
    max_volume: float # максимальний об'єм для друку
    max_items: int # максимальна кількість моделей

def optimize_printing(print_jobs: List[Dict], constraints: Dict) -> Dict:
    print_jobs = sorted(print_jobs, key=lambda job: job["priority"])
    groups = []
    cur_group = []
    cur_group_volume = 0
    cur_group_time = 0
    for j in print_jobs:
        if len(cur_group) < constraints["max_items"] and cur_group_volume + j["volume"] <= constraints["max_volume"]:
            cur_group.append(j)
            cur_group_volume += j["volume"]
            cur_group_time = max(cur_group_time, j["print_time"])
        else:
            groups.append(cur_group)
            cur_group = [j]
            cur_group_volume = j["volume"]
            cur_group_time = j["print_time"]
    if cur_group:
        groups.append(cur_group)
    total_time = sum(max(j["print_time"] for j in group) for group in groups)
    print_order = [j["id"] for group in groups for j in group]
    return {
        "print_order": print_order, # порядок друку завдань
        "total_time": total_time # загальний час у хвилинах
    }

def test_printing_optimization():
    test1_jobs = [
        {"id": "M1", "volume": 100, "priority": 1, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 1, "print_time": 150}
    ]
    test2_jobs = [
        {"id": "M1", "volume": 100, "priority": 2, "print_time": 120},  
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},  
        {"id": "M3", "volume": 120, "priority": 3, "print_time": 150}  
    ]
    test3_jobs = [
        {"id": "M1", "volume": 250, "priority": 1, "print_time": 180},
        {"id": "M2", "volume": 200, "priority": 1, "print_time": 150},
        {"id": "M3", "volume": 180, "priority": 2, "print_time": 120}
    ]

    constraints = {
        "max_volume": 300,
        "max_items": 2
    }

    print('|--------------------------------------|')
    print("  Тест 1 (однаковий пріоритет):")
    result1 = optimize_printing(test1_jobs, constraints)
    print(f"  Порядок друку: {result1['print_order']}")
    print(f"  Загальний час: {result1['total_time']} хвилин")
    print('|--------------------------------------|')
    print("  Тест 2 (різні пріоритети):")
    result2 = optimize_printing(test2_jobs, constraints)
    print(f"  Порядок друку: {result2['print_order']}")
    print(f"  Загальний час: {result2['total_time']} хвилин")
    print('|--------------------------------------|')
    print("  Тест 3 (перевищення обмежень):")
    result3 = optimize_printing(test3_jobs, constraints)
    print(f"  Порядок друку: {result3['print_order']}")
    print(f"  Загальний час: {result3['total_time']} хвилин")
    print('|--------------------------------------|')


if __name__ == "__main__":
    test_printing_optimization()
