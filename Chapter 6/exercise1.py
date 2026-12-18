class Person:
  def __init__(self, name, age, gender):
    self._name = name
    self._age = age
    self._gender = gender 

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = value

    @property
    def age(self):
        return self._age

    @age.setter
    def name(self, value):
        self._age = value

    @property
    def gender(self):
        return gender

    @gender.setter
    def gender(self, value):
        self._gender = value

        def __str__(self):
            return f"{self._name} ({self._age}. {self._gender})"

p1 = Person('Michael', 45, 'N')
print(p1)
    