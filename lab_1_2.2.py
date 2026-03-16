from string import ascii_uppercase
class Alphabet:

    def __init__(self, lang, letters):
        self.lang = lang
        self.letters = list(letters)

    def print(self):
        print("Буквы алфавита:", " ".join(self.letters))

    def letters_num(self):
        return len(self.letters)

class EngAlphabet(Alphabet):

    __letters_num = 26

    def __init__(self):
        super().__init__('En', ascii_uppercase)

    def is_en_letter(self, letter):
        return letter.upper() in self.letters

    def letters_num(self):
        return self.__letters_num

    @staticmethod
    def example():
        return "This is an example of English text."
eng = EngAlphabet()

eng.print()

print("Количество букв:", eng.letters_num())

print("Является ли буква английской:", eng.is_en_letter('Ф'))

print("Пример текста:", EngAlphabet.example())