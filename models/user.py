from models.project import Project

class Person:

    def __init__(self, name):
        self.name = name

    # Name Guard
    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, name):
        if not isinstance(name, str) or len(name.strip()) == 0:
            raise ValueError("Name must be a string")
        self._name = name.strip()

    # Email Guard
    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        if not isinstance(value, str) or len(value.strip()) == 0 or "@" not in value:
            raise ValueError("Email must be a valid address containing '@'.")
        self._email = value.strip().lower()


class User(Person):
    # we need a class variable to list all users in order to get an output
    all_users = []
    _id_counter = 1

    def __init__(self, name, email=None):
        super().__init__(name)

        self.id = User._id_counter
        self.projects = []
        # Reference I got from Class Song

        if email:
            self.email = email
        else:
            self.email = self.generate_email()

        User.all_users.append(self)
        User._id_counter += 1

    # Extra attr --- Email Generator
    def generate_email(self, domain="mycode.com"):
        # joins all names and removes the spaces
        clean_name = ".".join(self.name.lower().split())

        duplicate_name = any(
            u.name.lower() == self.name.lower() for u in User.all_users
        )
        if duplicate_name:
            return f"{clean_name}{self.id}@{domain}"
        else:
            return f"{clean_name}@{domain}"

    def get_projects(self):
        return Project.get_by_user_id(self.id)

    # users to a dictionary
    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email
        }

    @classmethod
    def from_dict(cls, data):
        user = cls(data["name"], data["email"])
        user.id = data["id"]
        cls._id_counter = max(cls._id_counter, user.id + 1)
        return user

    @classmethod
    def find_by_id(cls, user_id):
        """Return the user with this ID, or None."""
        for user in cls.all_users:
            if user.id == user_id:
                return user
        return None

    def __repr__(self):
        return f"User(id={self.id}, name='{self.name}', email='{self.email}')"