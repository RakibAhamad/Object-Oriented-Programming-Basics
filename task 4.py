class User:

    def __init__(self, name, birthyear):
        self.name = name
        self.birthyear = birthyear

    def get_name (self):
        return self.name.Upper()

    def age (self, current_year=2023):
        age = current_year - self.birthyear
        return age

user = User("John", 1999)
print(user.get_name())