from typing import List, Union, Tuple,Dict

#List of integerat
numbers: List[int] = [1,2,3,4,5]

# Tupe of a string and an integer
person: Tuple[str,int] = ("Alice", 30)

#DIctionary with string and an integer
scores: Dict[str, int] = {"Alice": 90, "Bob":85}

#Union type for varibles that can hold multiple types
identifier: Union[int, str] = "ID123"
identifier = 1234 

n: int = 5

name: str = "Harry"


def sum(a: int,b : int) -> int:
    return a+b
