"""
Unit тестове за Strategy Pattern имплементацията
"""

import pytest
from strategy_pattern import (
    Sorter,
    BubbleSortStrategy,
    QuickSortStrategy,
    MergeSortStrategy
)


def test_bubble_sort_strategy():
    """Тест за Bubble Sort стратегията"""
    strategy = BubbleSortStrategy()
    data = [64, 34, 25, 12, 22, 11, 90, 5]
    result = strategy.sort(data)
    assert result == [5, 11, 12, 22, 25, 34, 64, 90]
    assert data == [64, 34, 25, 12, 22, 11, 90, 5]  # Оригиналът не трябва да се променя


def test_quick_sort_strategy():
    """Тест за Quick Sort стратегията"""
    strategy = QuickSortStrategy()
    data = [64, 34, 25, 12, 22, 11, 90, 5]
    result = strategy.sort(data)
    assert result == [5, 11, 12, 22, 25, 34, 64, 90]
    assert data == [64, 34, 25, 12, 22, 11, 90, 5]  # Оригиналът не трябва да се променя


def test_merge_sort_strategy():
    """Тест за Merge Sort стратегията"""
    strategy = MergeSortStrategy()
    data = [64, 34, 25, 12, 22, 11, 90, 5]
    result = strategy.sort(data)
    assert result == [5, 11, 12, 22, 25, 34, 64, 90]
    assert data == [64, 34, 25, 12, 22, 11, 90, 5]  # Оригиналът не трябва да се променя


def test_sorter_with_bubble_sort():
    """Тест за Sorter класа с Bubble Sort"""
    sorter = Sorter(BubbleSortStrategy())
    data = [3, 1, 4, 1, 5, 9, 2, 6]
    result = sorter.sort(data)
    assert result == [1, 1, 2, 3, 4, 5, 6, 9]


def test_sorter_with_quick_sort():
    """Тест за Sorter класа с Quick Sort"""
    sorter = Sorter(QuickSortStrategy())
    data = [3, 1, 4, 1, 5, 9, 2, 6]
    result = sorter.sort(data)
    assert result == [1, 1, 2, 3, 4, 5, 6, 9]


def test_sorter_with_merge_sort():
    """Тест за Sorter класа с Merge Sort"""
    sorter = Sorter(MergeSortStrategy())
    data = [3, 1, 4, 1, 5, 9, 2, 6]
    result = sorter.sort(data)
    assert result == [1, 1, 2, 3, 4, 5, 6, 9]


def test_sorter_strategy_change():
    """Тест за промяна на стратегията по време на изпълнение"""
    sorter = Sorter(BubbleSortStrategy())
    data = [5, 2, 8, 1, 9]
    
    # Първо с Bubble Sort
    result1 = sorter.sort(data)
    assert result1 == [1, 2, 5, 8, 9]
    
    # Променяме стратегията на Quick Sort
    sorter.set_strategy(QuickSortStrategy())
    result2 = sorter.sort(data)
    assert result2 == [1, 2, 5, 8, 9]
    
    # Променяме стратегията на Merge Sort
    sorter.set_strategy(MergeSortStrategy())
    result3 = sorter.sort(data)
    assert result3 == [1, 2, 5, 8, 9]


def test_empty_list():
    """Тест с празен списък"""
    sorter = Sorter(BubbleSortStrategy())
    result = sorter.sort([])
    assert result == []


def test_single_element():
    """Тест с един елемент"""
    sorter = Sorter(QuickSortStrategy())
    result = sorter.sort([42])
    assert result == [42]


def test_already_sorted():
    """Тест с вече сортиран списък"""
    sorter = Sorter(MergeSortStrategy())
    data = [1, 2, 3, 4, 5]
    result = sorter.sort(data)
    assert result == [1, 2, 3, 4, 5]
