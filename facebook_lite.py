import time
import random
import json

def save_system():
    # This gathers your current variables and writes them to a file
    data_to_save = {
        "my_bio": my_bio,
        "following": following,
        "followers": followers,
        "friname": friname,
        "fri": fri,
        "title": title,
        "my_post": my_post,
        "current_likes": current_likes,
        "password": users["main"]["password"]
    }
    with open("user_save.json", "w") as f:
        json.dump(data_to_save, f)

def load_system():
    try:
        with open("user_save.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return None

all_users = [
    {"id": 1, "name": "Mike", "friends": ["Sarah", "Jordan", "Olivia", "Sophia", "Sofia", "Victoria", "Chloe", "Andrew", "Aubrey", "Zoe", "Maverick", "Bella"], "followers": 142, "location": "New York", "bio": "Building a new social network."},
    {"id": 2, "name": "Sarah", "friends": ["Mike", "Emma", "Isabella", "Evelyn", "Aria", "Carter", "Eleanor", "Isaac", "Aurora", "Ian"], "followers": 890, "location": "London", "bio": "Coffee lover and traveler."},
    {"id": 3, "name": "Alex", "friends": ["Ava", "Layla", "Ezra", "Ryan", "Hunter"], "followers": 54, "location": "Berlin", "bio": "Digital artist."},
    {"id": 4, "name": "Jordan", "friends": ["Mike", "Alex", "Noah", "Lucas"], "followers": 1205, "location": "Toronto", "bio": "Tech enthusiast."},
    {"id": 5, "name": "Emma", "friends": ["Sarah", "Liam", "Mason", "Amelia", "Camila", "Grace", "Nora", "Ellie", "Violet"], "followers": 312, "location": "Sydney", "bio": "Living life one day at a time."},
    {"id": 6, "name": "Liam", "friends": ["Emma", "Mason", "Jack", "Julian", "Asher", "Natalie", "Audrey"], "followers": 98, "location": "Dublin", "bio": "Writer and dreamer."},
    {"id": 7, "name": "Olivia", "friends": ["Mike", "Charlotte", "Mila", "Charles"], "followers": 2431, "location": "Paris", "bio": "Fashion and photography."},
    {"id": 8, "name": "Noah", "friends": ["Jordan", "Mia", "Sebastian", "Scarlett", "Luke", "Christopher", "Hazel", "Jonathan"], "followers": 15, "location": "Oslo", "bio": "Learning to code."},
    {"id": 9, "name": "Ava", "friends": ["Alex", "Isabella", "Amelia", "Elizabeth", "Madison"], "followers": 677, "location": "Madrid", "bio": "Foodie and chef."},
    {"id": 10, "name": "Ethan", "friends": ["Mia", "Henry", "Levi", "Zoey", "Addison", "Adrian", "Brooklyn"], "followers": 432, "location": "Tokyo", "bio": "Gamer for life."},
    {"id": 11, "name": "Sophia", "friends": ["Mike", "Sofia", "Aubrey", "Bella"], "followers": 112, "location": "Rome", "bio": "History buff."},
    {"id": 12, "name": "Mason", "friends": ["Emma", "Liam", "Emily"], "followers": 89, "location": "Chicago", "bio": "Sports fan."},
    {"id": 13, "name": "Isabella", "friends": ["Sarah", "Ava"], "followers": 1560, "location": "Austin", "bio": "Musician."},
    {"id": 14, "name": "Logan", "friends": ["Harper", "Theodore", "Miles", "Connor"], "followers": 34, "location": "Seattle", "bio": "Hiking is my therapy."},
    {"id": 15, "name": "Mia", "friends": ["Ethan", "Noah"], "followers": 298, "location": "Denver", "bio": "Aspiring astronaut."},
    {"id": 16, "name": "Lucas", "friends": ["Jordan", "James", "Daniel"], "followers": 75, "location": "Miami", "bio": "Beach life."},
    {"id": 17, "name": "Charlotte", "friends": ["Olivia", "Mila", "Stella", "Claire"], "followers": 3201, "location": "Vienna", "bio": "Classic art fan."},
    {"id": 18, "name": "Jack", "friends": ["Liam", "Benjamin", "Matthew", "Owen", "Joshua", "Grayson", "Elias"], "followers": 441, "location": "Seoul", "bio": "K-pop enthusiast."},
    {"id": 19, "name": "Amelia", "friends": ["Emma", "Ava"], "followers": 88, "location": "Cairo", "bio": "Archaeology student."},
    {"id": 20, "name": "Aiden", "friends": ["Wyatt", "Thomas", "Charles", "Leah", "Colton", "Connor"], "followers": 512, "location": "Dubai", "bio": "Skydiving fan."},
    {"id": 21, "name": "Harper", "friends": ["Logan"], "followers": 19, "location": "Stockholm", "bio": "Minimalist."},
    {"id": 22, "name": "James", "friends": ["Mia", "Lucas", "Alexander"], "followers": 670, "location": "Boston", "bio": "Marathon runner."},
    {"id": 23, "name": "Evelyn", "friends": ["Sarah"], "followers": 120, "location": "Lisbon", "bio": "Vlogger."},
    {"id": 24, "name": "Benjamin", "friends": ["Jack", "Mike", "Ella"], "followers": 332, "location": "Vancouver", "bio": "Outdoor enthusiast."},
    {"id": 25, "name": "Abigail", "friends": ["Mike", "Sofia"], "followers": 9, "location": "Portland", "bio": "Baker."},
    {"id": 26, "name": "Henry", "friends": ["Ethan", "Charles"], "followers": 884, "location": "Prague", "bio": "History lover."},
    {"id": 27, "name": "Emily", "friends": ["Mason"], "followers": 145, "location": "Warsaw", "bio": "Student."},
    {"id": 28, "name": "Sebastian", "friends": ["Noah"], "followers": 56, "location": "Munich", "bio": "Engineer."},
    {"id": 29, "name": "Elizabeth", "friends": ["Ava"], "followers": 231, "location": "Brussels", "bio": "Linguist."},
    {"id": 30, "name": "Alexander", "friends": ["James"], "followers": 402, "location": "Geneva", "bio": "Watch collector."},
    {"id": 31, "name": "Mila", "friends": ["Charlotte", "Olivia"], "followers": 771, "location": "Amsterdam", "bio": "Cyclist."},
    {"id": 32, "name": "Jacob", "friends": ["Logan", "Aiden"], "followers": 12, "location": "Helsinki", "bio": "Snowboarder."},
    {"id": 33, "name": "Ella", "friends": ["Benjamin"], "followers": 932, "location": "Budapest", "bio": "Night owl."},
    {"id": 34, "name": "Michael", "friends": ["Charles", "Wyatt"], "followers": 55, "location": "Montreal", "bio": "Hockey fan."},
    {"id": 35, "name": "Avery", "friends": ["Sarah", "Hannah", "Christian"], "followers": 210, "location": "Atlanta", "bio": "Entrepreneur."},
    {"id": 36, "name": "Daniel", "friends": ["Lucas"], "followers": 339, "location": "Phoenix", "bio": "Hiker."},
    {"id": 37, "name": "Sofia", "friends": ["Mike", "Sophia", "Abigail"], "followers": 1104, "location": "Milan", "bio": "Designer."},
    {"id": 38, "name": "Matthew", "friends": ["Jack"], "followers": 22, "location": "Dallas", "bio": "Cowboys fan."},
    {"id": 39, "name": "Camila", "friends": ["Emma"], "followers": 487, "location": "Barcelona", "bio": "Architecture student."},
    {"id": 40, "name": "Jackson", "friends": ["Charles", "Nathan"], "followers": 91, "location": "Houston", "bio": "Space fan."},
    {"id": 41, "name": "Aria", "friends": ["Sarah"], "followers": 612, "location": "Lyon", "bio": "Gourmet cook."},
    {"id": 42, "name": "Levi", "friends": ["Ethan"], "followers": 44, "location": "Kyoto", "bio": "Zen seeker."},
    {"id": 43, "name": "Scarlett", "friends": ["Noah"], "followers": 820, "location": "Nice", "bio": "Sea lover."},
    {"id": 44, "name": "David", "friends": ["Logan", "Aiden"], "followers": 103, "location": "Delhi", "bio": "Full stack dev."},
    {"id": 45, "name": "Victoria", "friends": ["Mike"], "followers": 2901, "location": "Mumbai", "bio": "Actor."},
    {"id": 46, "name": "Leo", "friends": ["Charles", "Lily"], "followers": 77, "location": "Bangkok", "bio": "Travel blogger."},
    {"id": 47, "name": "Madison", "friends": ["Ava"], "followers": 445, "location": "Singapore", "bio": "Investor."},
    {"id": 48, "name": "Julian", "friends": ["Liam"], "followers": 12, "location": "Hong Kong", "bio": "Urban explorer."},
    {"id": 49, "name": "Grace", "friends": ["Emma"], "followers": 673, "location": "Cape Town", "bio": "Nature lover."},
    {"id": 50, "name": "Wyatt", "friends": ["Aiden", "Charles", "Michael"], "followers": 150, "location": "Johannesburg", "bio": "Adventure seeker."},
    {"id": 51, "name": "Chloe", "friends": ["Mike"], "followers": 99, "location": "Athens", "bio": "Philosophy student."},
    {"id": 52, "name": "Carter", "friends": ["Sarah"], "followers": 321, "location": "Istanbul", "bio": "Photographer."},
    {"id": 53, "name": "Penelope", "friends": ["Sarah", "Avery", "Hannah", "Christian"], "followers": 18, "location": "Ankara", "bio": "Artist."},
    {"id": 54, "name": "Owen", "friends": ["Jack"], "followers": 554, "location": "Moscow", "bio": "Chess player."},
    {"id": 55, "name": "Layla", "friends": ["Alex"], "followers": 102, "location": "Zurich", "bio": "Finance."},
    {"id": 56, "name": "Theodore", "friends": ["Logan", "Aiden"], "followers": 47, "location": "Geneva", "bio": "Scientist."},
    {"id": 57, "name": "Riley", "friends": ["Charles", "Lily"], "followers": 882, "location": "Luxembourg", "bio": "Collector."},
    {"id": 58, "name": "Luke", "friends": ["Noah"], "followers": 31, "location": "Antwerp", "bio": "Student."},
    {"id": 59, "name": "Zoey", "friends": ["Ethan"], "followers": 440, "location": "Copenhagen", "bio": "Eco warrior."},
    {"id": 60, "name": "Asher", "friends": ["Liam"], "followers": 66, "location": "Bergen", "bio": "Fisherman."},
    {"id": 61, "name": "Nora", "friends": ["Emma"], "followers": 1203, "location": "Malmo", "bio": "Designer."},
    {"id": 62, "name": "Thomas", "friends": ["Aiden", "Logan"], "followers": 84, "location": "Oporto", "bio": "Wine expert."},
    {"id": 63, "name": "Lily", "friends": ["Charles", "Leo", "Riley"], "followers": 331, "location": "Valencia", "bio": "Sunshine lover."},
    {"id": 64, "name": "Andrew", "friends": ["Mike"], "followers": 90, "location": "Seville", "bio": "Dancer."},
    {"id": 65, "name": "Eleanor", "friends": ["Sarah"], "followers": 712, "location": "Bilbao", "bio": "Professor."},
    {"id": 66, "name": "Joshua", "friends": ["Jack"], "followers": 5, "location": "Bordeaux", "bio": "Oenologist."},
    {"id": 67, "name": "Hannah", "friends": ["Sarah", "Avery", "Penelope", "Christian"], "followers": 443, "location": "Toulouse", "bio": "Student."},
    {"id": 68, "name": "Ezra", "friends": ["Alex"], "followers": 112, "location": "Strasbourg", "bio": "Baker."},
    {"id": 69, "name": "Lillian", "friends": ["Logan", "Aiden"], "followers": 19, "location": "Florence", "bio": "Art history fan."},
    {"id": 70, "name": "Charles", "friends": ["Mike", "Olivia", "Ethan", "Aiden", "Michael", "Jackson", "Leo", "Wyatt", "Riley", "Lily", "Stella", "Nathan", "Savannah", "Claire"], "followers": 876, "location": "Venice", "bio": "Sailor."},
    {"id": 71, "name": "Addison", "friends": ["Ethan"], "followers": 54, "location": "Naples", "bio": "Pizza lover."},
    {"id": 72, "name": "Christopher", "friends": ["Noah"], "followers": 221, "location": "Palermo", "bio": "History buff."},
    {"id": 73, "name": "Aubrey", "friends": ["Mike", "Sophia"], "followers": 902, "location": "Verona", "bio": "Romantic."},
    {"id": 74, "name": "Isaac", "friends": ["Sarah"], "followers": 33, "location": "Bologna", "bio": "Student."},
    {"id": 75, "name": "Ellie", "friends": ["Emma"], "followers": 554, "location": "Turin", "bio": "Coffee snob."},
    {"id": 76, "name": "Miles", "friends": ["Logan"], "followers": 87, "location": "Catania", "bio": "Volcano fan."},
    {"id": 77, "name": "Stella", "friends": ["Charlotte", "Charles"], "followers": 1102, "location": "Genoa", "bio": "Explorer."},
    {"id": 78, "name": "Grayson", "friends": ["Jack"], "followers": 44, "location": "Bari", "bio": "Chef."},
    {"id": 79, "name": "Natalie", "friends": ["Liam"], "followers": 331, "location": "Lucca", "bio": "Artist."},
    {"id": 80, "name": "Ryan", "friends": ["Alex"], "followers": 12, "location": "Pisa", "bio": "Student."},
    {"id": 81, "name": "Zoe", "friends": ["Mike"], "followers": 678, "location": "Siena", "bio": "Dreamer."},
    {"id": 82, "name": "Nathan", "friends": ["Charles", "Jackson"], "followers": 91, "location": "Padua", "bio": "Scholar."},
    {"id": 83, "name": "Leah", "friends": ["Aiden"], "followers": 443, "location": "Parma", "bio": "Foodie."},
    {"id": 84, "name": "Adrian", "friends": ["Ethan"], "followers": 25, "location": "Modena", "bio": "Speed fan."},
    {"id": 85, "name": "Hazel", "friends": ["Noah"], "followers": 881, "location": "Trieste", "bio": "Reader."},
    {"id": 86, "name": "Christian", "friends": ["Sarah", "Avery", "Penelope", "Hannah"], "followers": 103, "location": "Brescia", "bio": "Fan."},
    {"id": 87, "name": "Violet", "friends": ["Emma"], "followers": 339, "location": "Prato", "bio": "Student."},
    {"id": 88, "name": "Maverick", "friends": ["Mike"], "followers": 77, "location": "Reggio", "bio": "Pilot."},
    {"id": 89, "name": "Aurora", "friends": ["Sarah"], "followers": 1204, "location": "Ravenna", "bio": "Poet."},
    {"id": 90, "name": "Colton", "friends": ["Aiden"], "followers": 15, "location": "Livorno", "bio": "Fisherman."},
    {"id": 91, "name": "Savannah", "friends": ["Charles"], "followers": 442, "location": "Foggia", "bio": "Traveler."},
    {"id": 92, "name": "Elias", "friends": ["Jack"], "followers": 88, "location": "Rimini", "bio": "Beach fan."},
    {"id": 93, "name": "Audrey", "friends": ["Liam"], "followers": 773, "location": "Salerno", "bio": "Writer."},
    {"id": 94, "name": "Hunter", "friends": ["Alex"], "followers": 29, "location": "Ferrara", "bio": "Student."},
    {"id": 95, "name": "Brooklyn", "friends": ["Ethan"], "followers": 551, "location": "Sassari", "bio": "Artist."},
    {"id": 96, "name": "Jonathan", "friends": ["Noah"], "followers": 101, "location": "Latina", "bio": "Linguist."},
    {"id": 97, "name": "Bella", "friends": ["Mike", "Sophia"], "followers": 1903, "location": "Monza", "bio": "Racing fan."},
    {"id": 98, "name": "Connor", "friends": ["Aiden", "Logan"], "followers": 42, "location": "Siracusa", "bio": "Traveler."},
    {"id": 99, "name": "Claire", "friends": ["Charlotte", "Charles"], "followers": 331, "location": "Pescara", "bio": "Surfer."},
    {"id": 100, "name": "Ian", "friends": ["Sarah"], "followers": 12, "location": "Bergamo", "bio": "Mountaineer."}
]

# --- SETUP AND LOADING LOGIC ---
users = {}
saved_data = load_system()

if saved_data:
    my_bio = saved_data["my_bio"]
    following = saved_data["following"]
    followers = saved_data["followers"]
    friname = saved_data["friname"]
    fri = saved_data["fri"]
    title = saved_data["title"]
    my_post = saved_data["my_post"]
    current_likes = saved_data["current_likes"]
    users["main"] = {"password": saved_data["password"]}
    print("Save file loaded successfully!")
else:
    # Initial setup for brand new users
    my_bio = ""
    following, followers, friname = [], [], []
    fri, current_likes = 0, 0
    my_post, title = "", ""
    password = input("Set password for main account: ")
    users["main"] = {"password": password}
    save_system()

# --- LOGIN LOOP ---
while True:
    pw = input("Enter password to login as main: ")
    if users["main"]["password"] == pw:
        print("Login successful!")
        time.sleep(0.2)
        req = random.randint(4, 9)
        pend_req = random.sample(all_users, req)
        break
    else:
        print("Wrong password, try again.")

# --- MAIN APP LOOP ---
while True:
    io = input('''what do you want to do
                type "friends" to add friends and show your current friends
                type "follow" to see your current followers
                type "bio" to see your bio
                type "logout" to logout
                type "request" to see if someone has sent you a friend request or you have sent a friend request 
                type "chat" to chat
                type "post" to make a post
    ''')
    
    if io == "logout": 
        save_system() 
        print("Logged out successfully")
        break
    
    elif io == "friends":
        if fri == 0:
            add = input('you have 0 friends right now, Enter "add" to add friends: ')
            if add == "add":
                for user in all_users:
                    if "id" in user and "name" in user and "location" in user and "bio" in user and "followers" in user:
                        user_data = {key: value for key, value in user.items() if key in ["id", "name", "location", "bio","followers"]}
                        print(user_data)
                    else:
                        print("User does not have an ID or name.")
                while True:
                    try:
                        cc = int(input("enter the id you want to be friend with: "))
                    except ValueError:
                        print("Please enter a valid numeric ID.")
                        continue
                    selected = next((u for u in all_users if u["id"] == cc), None)
                    if selected:
                        fri += 1
                        friname.append(str(selected["name"]))
                        print(f"You are now friends with {selected['name']}")
                        if random.random() < 0.5:
                            followers.append(selected["name"])
                            print(f"{selected['name']}  has followed you")
                        save_system() # Added save
                        break
                    else:
                        print("No user found with that ID. Try again.")
                        continue
        else:
            xy = input("you have " + str(fri) + " friends, Enter find to know names of your friends or enter add to add more friends ")
            if xy == "find":
                print(friname)
            elif xy == "add":
                for user in all_users:
                    if "id" in user and "name" in user:
                        user_data = {key: value for key, value in user.items() if key in ["id", "name"]}
                        print(user_data)
                while True:
                    try:
                        qc = int(input("enter the id you want to be friend with: "))
                    except ValueError:
                        print("Please enter a valid numeric ID.")
                        continue
                    selected = next((u for u in all_users if u["id"] == qc), None)
                    if selected:
                        if selected["name"] in friname:
                            print(f"You are already friends with {selected['name']}!")
                            continue
                        fri += 1
                        friname.append(str(selected["name"]))
                        print(f"You are now friends with {selected['name']}")
                        if random.random() < 0.5:
                            followers.append(selected["name"])
                            print(f"{selected['name']}  has followed you")
                        save_system() # Added save
                        break
                    continue

    elif io == "follow":
        cv = input("do you want to follow your friends or see that has someone has followed you type 'follow' or 'following' or you can see how many followers your friend hav by entring friend 'followers': ")
        if cv == "follow":
            print("you can follow", fri, "friends which is,", friname)
            following_name = input("enter the name of the person you want to follow")
            if following_name in friname:
                if following_name in following:
                    print("you are already following this person")
                else:
                    following.append(following_name)
                    print("you are now following", following_name)
                    save_system() # Added save
            else:
                print("the name is not in your friend list")
        elif cv == "following":
            print("you are following", following)
        elif cv == "friend followers":
            if not friname:
                print("You don't have any friends yet!")
            else:
                print("\nYour friends and their follower counts:")
                print("-" * 40)
                for friend_name in friname:
                    friend_data = next((u for u in all_users if u["name"] == friend_name), None)
                    if friend_data:
                        print(f"{friend_data['name']}: {friend_data['followers']} followers")
                    else:
                        print(f"{friend_name}: Data not found")
                print("-" * 40)

    elif io == "bio":
        boi = input("do you want to see your bio type 'my' or type 'other' to see your friend bio:")
        if boi == "others":
            if fri == 0:
                print("you dont have any friend go to friend button to make new friend ")
            else:
                for frinam in friname:
                    frinam_data = next((u for u in all_users if u['name'] == frinam), None)
                    if frinam_data:
                        print(f"Name: {frinam_data['name']} , Bio: {frinam_data['bio']} , ID: {frinam_data['id']}")
                    else:
                        print("Friend data missing")  
        elif boi == "my":
            if not my_bio:
                print("your bio is empty")
                time.sleep(0.3)
                my_bio = input("Enter your bio: ")
                print(" Your Bio is:", my_bio)
                save_system() # Added save
            else:
                print("Your Bio is:", my_bio)
        else:
            print("syntax error")

    elif io == "request":
        if not pend_req:
            print(" you dont have any pending request")
        else:
            print(f"You have {len(pend_req)} friend request(s):")
            for person in pend_req[:]:
                print(f"Name: {person['name']} ID: {person['id']} BIO: {person['bio']}")
                nope = input("do you want to accept the request type 'yes' or 'no' ")
                if nope == "yes":
                    friname.append(person['name'])
                    fri += 1
                    print(f" new friend added. Name:{person['name']}")
                    save_system() # Added save
                    pend_req.remove(person)
                else:
                    print("request not accepted")
                    pend_req.remove(person)

    elif io == "chat":
        print("you can only chat with your friends , you are friends with", friname)
        chatty = input("Enter name: ")
        
        print("loading.....")
        time.sleep(1)
        responses = ["thats cool", "yup i love mark zuckerburg", "very funny you are", "yup i agreed"]
        print(f"{chatty}: hi how its going")
        while True:
            you = input("You: ")
            if you == "exit":
                print(f"{chatty}: bye!")
                break
            print(f"{chatty}: {random.choice(responses)}")
        else:
            print("you can only chat with your friends")
            
    elif io == "post":
        if title !="":
            growth=random.randint(5,236)    
            current_likes += growth
            print(f"your post has {current_likes} likes")
            print("_" *150)
        
        post_list = [
            {"title": "Morning Coffee Thoughts", "body": "There is something so peaceful about the house before anyone else wakes up. Just me, my caffeine, and the sunrise.", "likes": 0},
            {"title": "Big News!", "body": "I am so excited to finally announce that I've started a new position as a Senior Developer!", "likes": 0},
            {"title": "Weekend Vibes", "body": "Finally made it to the mountains. The air is thinner up here, but the view is definitely worth the hike!", "likes": 0},
            {"title": "Throwback Thursday", "body": "Found this old photo from 10 years ago today.", "likes": 0}
        ]
        
        title = input("enter title for your post: ")
        time.sleep(0.6)
        my_post = input("enter your post: ")
        save_system() # Added save
        
        time.sleep(0.4)
        print(title)
        print(my_post)
        cot = random.randint(2, 4)
        other_post = random.sample(post_list, cot)
        for p in other_post:
            p["likes"] += random.randint(0, 100)
            print(p["title"])
            print("_" * 20)
            print(p["body"])
            print(f"Likes: {p['likes']}")
            print("-" * 170)