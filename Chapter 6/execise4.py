class Worker:
    def __init__(self, name, salary, years_worker):
        self._name = name
        self.salary = salary
        self.years_worker = years_worker

    def name(self):
        return self._name

    def pension(self):
        return self.years_worker * 0.10 * self.salary

class Manager(Worker):
    def pension(self):
        return self.years_worker * 0.20 * self.salary

class Executive(Manager):
    def pension(self):
        return self.years_worker * 0.30 * self.salary

worker = Worker("Ahmed", 10000, 5)
manager = Manager("Mohamed", 15000, 10)
executive = Executive("Ali", 20000, 15)

print(worker.name(), worker.pension())
print(manager.name(), manager.pension())
print(executive.name(), executive.pension())
