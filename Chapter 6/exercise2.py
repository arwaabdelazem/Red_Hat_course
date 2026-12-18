class person:
    def __init__(self, name, age, gender):
        self._name= name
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
    def age(self, value):
        self._name = value

    @property
    def gender(self):
        return self._name 

    @gender.setter
    def gender(self, value):
        self._gender = value

    def __str__(self):
        return f"{self._name} ({self._age}. {self._gender})"

class Family:
    def __init__(self, parent1, parent2, *children):
        self.parnet1 = parent1 
        self.parent2 = parent2
        self.children = list(children)

    def add(self, child):
        self.children.append(child)

    def __str__(self):
        result = f"Perents: {self.parnet1}. {self.parent2}"  
        if self.children:
            kids = ", ".join(str(c) for c in self.children)
            result += f"Children: {kids}"
        else:
            result += "Childern: None"
        return result

dad = person('Michael', 45, 'M')
mom = person('sarah', 42, 'F')
c1 = person('Ali', 15, 'M')
c2 =  person('Mona', 12, 'F')

fam = Family(dad, mom, c1)
fam.add(c2)
print(fam)