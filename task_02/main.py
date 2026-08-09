import re
from typing import Callable, Generator

def generator_numbers(text: str) -> Generator[float, None, None]:

    # determind real numbers
    pattern = r" (\d+\.\d+) "
    for match in re.finditer(pattern, text):
        yield float(match.group(1))# convert string to float and take group 1 as we need data only inside ()

# inpurt params: text and function generator_numbers where input param has typ str and return type Generator[float, None, None]
def sum_profit(text: str, func: Callable[[str], Generator[float, None, None]]) -> float:
    return sum(func(text))

if __name__ == "__main__":
    text = "Загальний дохід працівника складається з декількох частин: 1000.01 як основний дохід, доповнений додатковими надходженнями 27.45 і 324.00 доларів."
    total_income = sum_profit(text, generator_numbers)
    print(f"Загальний дохід: {total_income}")