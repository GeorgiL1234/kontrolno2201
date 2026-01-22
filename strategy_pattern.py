"""
Strategy Pattern Implementation in Python

Този пример демонстрира Strategy Pattern за различни стратегии за сортиране на списък.
"""

from abc import ABC, abstractmethod
from typing import List


class SortStrategy(ABC):
    """Абстрактен клас, който дефинира интерфейса за стратегиите за сортиране"""
    
    @abstractmethod
    def sort(self, data: List[int]) -> List[int]:
        """Сортира списъка и го връща"""
        pass


class BubbleSortStrategy(SortStrategy):
    """Конкретна стратегия: Bubble Sort"""
    
    def sort(self, data: List[int]) -> List[int]:
        """Имплементация на Bubble Sort алгоритъм"""
        arr = data.copy()
        n = len(arr)
        for i in range(n):
            for j in range(0, n - i - 1):
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
        return arr
    
    def __str__(self):
        return "Bubble Sort"


class QuickSortStrategy(SortStrategy):
    """Конкретна стратегия: Quick Sort"""
    
    def sort(self, data: List[int]) -> List[int]:
        """Имплементация на Quick Sort алгоритъм"""
        arr = data.copy()
        return self._quick_sort(arr)
    
    def _quick_sort(self, arr: List[int]) -> List[int]:
        """Рекурсивна функция за Quick Sort"""
        if len(arr) <= 1:
            return arr
        
        pivot = arr[len(arr) // 2]
        left = [x for x in arr if x < pivot]
        middle = [x for x in arr if x == pivot]
        right = [x for x in arr if x > pivot]
        
        return self._quick_sort(left) + middle + self._quick_sort(right)
    
    def __str__(self):
        return "Quick Sort"


class MergeSortStrategy(SortStrategy):
    """Конкретна стратегия: Merge Sort"""
    
    def sort(self, data: List[int]) -> List[int]:
        """Имплементация на Merge Sort алгоритъм"""
        arr = data.copy()
        return self._merge_sort(arr)
    
    def _merge_sort(self, arr: List[int]) -> List[int]:
        """Рекурсивна функция за Merge Sort"""
        if len(arr) <= 1:
            return arr
        
        mid = len(arr) // 2
        left = self._merge_sort(arr[:mid])
        right = self._merge_sort(arr[mid:])
        
        return self._merge(left, right)
    
    def _merge(self, left: List[int], right: List[int]) -> List[int]:
        """Слива два сортирани списъка"""
        result = []
        i = j = 0
        
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
        
        result.extend(left[i:])
        result.extend(right[j:])
        return result
    
    def __str__(self):
        return "Merge Sort"


class Sorter:
    """Context клас, който използва стратегия за сортиране"""
    
    def __init__(self, strategy: SortStrategy):
        """
        Инициализира Sorter с конкретна стратегия
        
        Args:
            strategy: Стратегия за сортиране
        """
        self._strategy = strategy
    
    def set_strategy(self, strategy: SortStrategy):
        """Променя стратегията по време на изпълнение"""
        self._strategy = strategy
    
    def sort(self, data: List[int]) -> List[int]:
        """
        Сортира данните, използвайки текущата стратегия
        
        Args:
            data: Списък с числа за сортиране
            
        Returns:
            Сортиран списък
        """
        return self._strategy.sort(data)
    
    def get_strategy_name(self) -> str:
        """Връща името на текущата стратегия"""
        return str(self._strategy)


def main():
    """Демонстрация на Strategy Pattern"""
    
    # Тестови данни
    data = [64, 34, 25, 12, 22, 11, 90, 5]
    print(f"Оригинален списък: {data}\n")
    
    # Използване на Bubble Sort стратегия
    bubble_sorter = Sorter(BubbleSortStrategy())
    bubble_result = bubble_sorter.sort(data)
    print(f"Резултат с {bubble_sorter.get_strategy_name()}: {bubble_result}")
    
    # Промяна на стратегията на Quick Sort
    bubble_sorter.set_strategy(QuickSortStrategy())
    quick_result = bubble_sorter.sort(data)
    print(f"Резултат с {bubble_sorter.get_strategy_name()}: {quick_result}")
    
    # Използване на Merge Sort стратегия
    merge_sorter = Sorter(MergeSortStrategy())
    merge_result = merge_sorter.sort(data)
    print(f"Резултат с {merge_sorter.get_strategy_name()}: {merge_result}")
    
    # Демонстрация на динамична промяна на стратегията
    print("\n--- Демонстрация на динамична промяна на стратегията ---")
    sorter = Sorter(BubbleSortStrategy())
    
    strategies = [
        BubbleSortStrategy(),
        QuickSortStrategy(),
        MergeSortStrategy()
    ]
    
    for strategy in strategies:
        sorter.set_strategy(strategy)
        result = sorter.sort(data)
        print(f"{sorter.get_strategy_name()}: {result}")


if __name__ == "__main__":
    main()
