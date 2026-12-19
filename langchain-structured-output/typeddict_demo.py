from typing import TypedDict

class Person(TypedDict):

    name: str
    age: int

new_person: Person = {'name':'nitish', 'age':"35"}      # it will not give any error because the type of age is str not int but it should be int.
person: Person = {'name':'nitish', 'age':232}
# cce=Person(name='nitish', age=35)
print(new_person)
print(person)

# Data validation is not in the scope of TypedDict, 