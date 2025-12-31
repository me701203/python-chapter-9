class User:
    """user information"""
    def __init__(self, first_name, last_name, age, username):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.username = username
        self.login_attempts = 0

    def describe_user(self):
        """describing user info"""
        print(f"\nName : {self.first_name.title()} {self.last_name.title()} \nAge : {self.age} \nUsername: {self.username}")

    def greet_user(self):
        """personalized message to the user"""
        print(f"Hi {self.first_name.title()}")

    def increment_login_attempts(self):
        """adds one to the login attempts number"""
        self.login_attempts +=1

    def reset_login_attempts(self):
        """resets the number of login attempts"""
        self.login_attempts = 0

'''
user1 = User('mohamad','ebrahim',36,'moebr')
user2 = User('zahra','anvari',28,'zahan')
user3 = User('arash','sadeghi',42,'arsa')

user1.describe_user()
user2.describe_user()
user3.describe_user()

user1.greet_user()
user2.greet_user()
user3.greet_user()

print(user1.login_attempts)
user1.increment_login_attempts()
print(user1.login_attempts)
user1.increment_login_attempts()
print(user1.login_attempts)
user1.reset_login_attempts()
print(user1.login_attempts)
'''

class Privilages:
    """it stores privilages and can display them"""
    def __init__(self):
        self.privilages = ['can add post', 'can ban user', 'can delete post']

    def show_privilages(self):
        print(self.privilages)
        

class Admin(User):
    """a class to define admins"""
    def __init__(self, first_name, last_name, age, username):
        """
        Initialize attributes of the parent class.
        Then initialize attributes specific to an admin user.
        """
        super().__init__(first_name, last_name, age, username)
        self.privilages = Privilages()

admin1 = Admin('mo', 'ebi', 34, 'blank')
admin1.privilages.show_privilages()