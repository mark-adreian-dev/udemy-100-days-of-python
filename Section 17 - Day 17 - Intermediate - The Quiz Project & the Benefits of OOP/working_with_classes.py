class User:

    def __init__(self, firstname, lastname, age, email, password):
        print("New user being created...")
        self.firstname = firstname
        self.lastname = lastname
        self.age = age
        self.email = email
        self.password = password
        self.followers = 0
        self.following = 0

    def follow_account(self, user):
        user.followers += 1
        self.following += 1

    def get_user_full_name(self):
        return f"{self.firstname} {self.lastname}"

mark = User("John", "Doe", 30, "john.doe@example.com", "securepassword")
mike = User("Mike", "Smith", 25, "mike.smith@example.com", "anotherpassword")

mark.follow_account(mike)
print(f"Mark's followers: {mark.followers}")
print(f"Mark's following: {mark.following}")

print(f"Mike's followers: {mike.followers}")
print(f"Mike's following: {mike.following}")