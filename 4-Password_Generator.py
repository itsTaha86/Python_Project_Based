# imports
from abc import ABC, abstractmethod
from random import choice
import string

# Abstraction Class
class PasswordGeneratorAbstract(ABC):

    @abstractmethod
    def generate_password(self, length=8):
        pass

# Numeric Password generator
class NumericPasswordGenerator(PasswordGeneratorAbstract):

    letters = string.digits
    
    def generate_password(self, length=8):
        return "".join(str(choice(self.letters)) for _ in range(length))


# Letteral Password generator
class LetteralPasswordGenerator(PasswordGeneratorAbstract):

    letters = string.ascii_letters
    
    def generate_password(self, length=8):
        return "".join(choice(self.letters) for _ in range(length))

# Mixed Password generator
class MixedPasswordGenerator(PasswordGeneratorAbstract):

    letters = string.digits + string.ascii_letters
    
    def generate_password(self, length=8):
        return "".join(str(choice(self.letters)) for _ in range(length))

# Super Password generator
class MixedPasswordGenerator(PasswordGeneratorAbstract):

    letters = string.digits + string.ascii_letters + "!" + "@" + "#" + "$" + "%" + "&"
    
    def generate_password(self, length=8):
        return "".join(str(choice(self.letters)) for _ in range(length))




# Run the program  |__ if you want (-|-)__|
def run():
    generate = MixedPasswordGenerator()
    print(generate.generate_password())
run()