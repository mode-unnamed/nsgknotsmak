class StringUtils:
    @staticmethod
    def invert(string: str) -> str:
        return string[::-1]
    @staticmethod
    def normalize(string: str) -> str:
        return string.strip().lower()
class User:
    def __init__(self, name: str, role:str):
        self.name = name
        self.role = role
    @classmethod
    def from_string(cls, data_string: str):
        name, role = data_string.split(',', maxsplit=1)
        return cls(name.strip(), role.strip())
print(StringUtils.invert('салам'))
print(StringUtils.normalize('данные'))
user = User.from_string('admin;admin')
print(user.name)
print(user.role)