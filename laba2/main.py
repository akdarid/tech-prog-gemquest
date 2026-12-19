from abc import ABC, abstractmethod


class Pet(ABC):
    @abstractmethod
    def getName(self):
        pass

    @abstractmethod
    def getAge(self):
        pass

    @abstractmethod
    def getAgeInHumanYears(self):
        pass

    @abstractmethod
    def express(self):
        pass


class Animal(Pet):
    def __init__(self, name, age):
        self.__name = name
        self.__age = age

    def getName(self):
        return self.__name

    def getAge(self):
        return self.__age

    def happyBirthday(self):
        self.__age += 1


class Parrot(Animal):
    def getAgeInHumanYears(self):
        return self.getAge() * 5

    def express(self):
        print(f"{self.getName()} говорит: Привет!")


class Turtle(Animal):
    def getAgeInHumanYears(self):
        age = self.getAge()
        if age == 0:
            return 0
        return 15 + (age - 1) * 2

    def express(self):
        print(f"{self.getName()} прячется в панцирь.")


class Person:
    def __init__(self, name, pet=None):
        self.__name = name
        self.__pet = pet

    def setPet(self, pet):
        self.__pet = pet

    def getPetInfo(self):
        pet = self.__pet
        if pet is None:
            print(f"{self.__name}: пока нет питомца.")
            return

        print(f"{self.__name}: питомец {pet.getName()}")
        print(f"Возраст (лет): {pet.getAge()}")
        print(f"Возраст в человеческих годах: {pet.getAgeInHumanYears()}")
        pet.express()


def main():
    parrot = Parrot("Кеша", 2)
    parrot.happyBirthday()
    anya = Person("Аня", parrot)
    dima = Person("Дима")

    anya.getPetInfo()
    print()
    dima.getPetInfo()
    print()

    dima.setPet(Turtle("Тоша", 4))
    dima.getPetInfo()


if __name__ == "__main__":
    main()
