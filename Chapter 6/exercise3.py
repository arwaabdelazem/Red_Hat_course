class Person:
  def __init__(self, name, age, gender):
    self._name = name
    self._age = age
    self._gender = gender 

class Family:
    def __init__(self, father, mother, *children):
        self.father = father 
        self.mother = mother
        self.children = list(children)

    def add(self, child):
        self.children.append(child)

    def __str__(self):
        result = f"Father: {self.father}\n"
        result += f"Mother: {self.mother}\n"
        result += "Children: \n"

        for child in self.children:
            result +=str(child) + "\n"

            return result

    def __lt__(self, other):
        return len(self.children) < len(other.children)

    def __eq__(self, other):
        return len(self.children) == len(other.children)

    def __gt__(self, other):
        return len(self.children) > len(other.children)

father1 = Person("Ahmed", 50, "M")
mother1 = Person("Sara", 45, "F")

father2 = Person("Ali", 55, "F")
mother2 = Person("Mona", 48, "M")

child1 = Person("Omar", 20, "M")
child2 = Person("Mariam", 17, "F")
child3 = Person("Youssef", 12, "M")

family1 = Family(father1, mother1 ,child1)
family2 = Family(father1, mother1 ,child1, child2, child3)

print(family1 < family2)
print(family1 == family2)
print(family1 > family2)