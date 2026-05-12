class User: # and the init goal for liverpool 
    def __init__(self, username): # init function 
        self.username = username # username is an attribute
        self.followers = 0 # followers is an attribute
        self.followersNames = []

    def add_follower(self, followerName): # method
        self.followers += 1
        self.followersNames.append(followerName)


    def get_status(self): # method
        if self.followers >= 10:
            return "Influencer"
        else:
            return "Newbie"

# user1 = User("ahmed123") # object from class User

# user1.add_follower()
# user1.add_follower()
# user1.add_follower()
# user1.add_follower()
# user1.add_follower()
# user1.add_follower()
# user1.add_follower()
# user1.add_follower()
# user1.add_follower()
# user1.add_follower()
# user1.add_follower()
# user1.add_follower()
# user1.add_follower()
# user1.add_follower()
# user1.add_follower()
# user1.add_follower()
# user1.add_follower()
# user1.add_follower()
# user1.add_follower()
# print(user1.get_status())



class SocialSystem:
    def __init__(self):
        self.database = {} #{"ahmed123": User, "fouad": {"username": "fouad", "followers": 111}}

    # 1
    def create_profile(self, username):
        if username in self.database:
            print(f"Error: The username '{username}' is already taken!")
        else:
            self.database[username] = User(username)
            print(f"Success: Profile created for {username}.")
    # 2
    def bulk_create(self, names_list):
        for name in names_list:
            self.create_profile(name)

    def follow(self, follower_name, target_name):
        if follower_name in self.database and target_name in self.database:
            self.database[target_name].add_follower(follower_name)
            print(f"{follower_name} followed {target_name}!")
        else:
            print("Error: One or both usernames do not exist.")

    def check_rank(self, username):
        if username in self.database:
            user = self.database[username]
            print(f"{username} is currently a {user.get_status()}.")
        else:
            print("User not found.")

    def delete_profile(self, username):
        if username in self.database:
            del self.database[username]
            print(f"Account '{username}' deleted.")
        else:
            print(f"Cannot delete: User {username} doesn't exist.")

    def find_popular_users(self, threshold):
        print(f"--- Users with more than {threshold} followers ---")
        for user in self.database.values():
            if user.followers > threshold:
                print(f"- {user.username} has ({user.followers} followers)")

    def show_stats(self, username):
        if username in self.database:
            user = self.database[username]
            print(f"User: {user.username} | Followers: {user.followers} & they are:")
            for follower in user.followersNames:
                print(follower)
        else:
            print(f"User not found.")


my_app = SocialSystem()

my_app.bulk_create(["coding_pro", "python_fan", "tech_wizard"])

my_app.follow("python_fan", "coding_pro")
my_app.follow("tech_wizard", "coding_pro")

my_app.check_rank("coding_pro")

my_app.show_stats("coding_pro")

my_app.find_popular_users(1)

my_app.delete_profile("python_fan")
my_app.delete_profile("python_fan1234")