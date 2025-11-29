"""
Jonas Hemmett and Bea Saenger
Johannes.Hemmett@UVM.EDU and Bea.Saenger@UVM.EDU
CS 1210
"""

import random
import time

DEFAULT_GAME_SPEED = 1
"""
GAME_SPEED is the speed at which the horse race refreshes. 1 second by
default.
"""

DEFAULT_GAME_WIDTH = 120

DEFAULT_GAME_HEIGHT = 24

DEFAULT_MONEY = 1000

DEFAULT_ICON = "*"
   
HOUSE_EDGE = 0.05
"""
HOUSE_EDGE times 100 is the percentage that the house takes if the user wins
"""

NAMES = ["Horse", "Carrot", "Apple", "Truck", "Jim", "Speed", "Python", "Bob",
         "Steve", "Alex", "Jane", "Pan", "Boxy", "Reed", "Windy", "John",
         "Tic", "America", "King", "Victor", "UVM", "Jonas", "Mac", "Mike",
         "Demon", "Seth", "Queen", "Prince", "Girly", "Manly", "Pablo",
         "Juan", "Pick", "Bea", "Lisa", "Clayton", "Pumpkin", "Spice",
         "Racer", "Rose", "Tulip", "Sunny", "Cloud", "Red", "Orange", "Pink",
         "Lime", "Blue", "Sky", "Green", "Black", "White", "Shiny", "Skinny",
         "Fatso", "Patty", "One", "Two", "Three", "Four", "Five", "Six",
         "Seven", "Eight", "Heavy", "Light", "Easy", "Hard", "Harry", "Ron",
         "Snape", "Luke", "Leia", "Han", "Solo", "Chewie", "Star", "Peter",
         "Lois", "Stewie", "Griffin", "Brian", "Time", "Space", "Bender",
         "Fry", "Hermes", "Leela", "Doc", "Marty", "Morty", "Rick", "Bart",
         "Homer", "Marge", "Booky", "Nerd", "Smarty", "Roomy"]


def start_write():
    """
    the start_write function is used to reset the users save setting to the
    default settings.
    """
    
    
    with open("Save.txt", "w") as data:
            data.write(
                str(f"{DEFAULT_MONEY}, {DEFAULT_ICON}, "
            f"{DEFAULT_GAME_SPEED}, {DEFAULT_GAME_WIDTH}, "
            f"{DEFAULT_GAME_HEIGHT}"))
  
  
def game_money_read():
    """
    The money_read function is used to save the amount of money the user has
    to the save file.
    """
    
    try:
        with open("Save.txt", "r") as data:
            save = data.read()
                    
            save = save.split(", ")
                    
            money = float(save[0])
                    
            assert money >= 0
    except:
        """
        If the data can't be read, the data is reset to the default setting.
        """
        
        print("An error with your save file has occured. Your save has been "
              "reset.")
  
        print("")
        start_write()
        
        money = DEFAULT_MONEY
        
    return money


def game_money_write(money):
    """
    The money_write function saves the amount of money the user has to the
    save file.
    """
    
    try:
        """
        Imports other pieces of save data.
        """
        
        icon = game_icon_read()
        
        speed = game_speed_read()
                
        width = game_width_read()
        
        height = game_height_read()
                            
        with open("Save.txt", "w") as data:
                data.write(str
                           (f"{money}, {icon}, {speed}, {width}, {height}"))
    
    except:
        print("An error with your save file has occured. Your save has been "
              "reset.")
 
        start_write()
        
        game_continue("Game Money Write", "")
     
     
def game_icon_read():
    """
    The icon_read function is used to save the horse icon the user has
    to the save file.
    """
    
    try:
        with open("Save.txt", "r") as data:
            """
            This part splits the save file into separate parts and selects the
            necessary part.
            """
            
            save = data.read()
                    
            save = save.split(", ")
                    
            icon = save[1]
    except:
        """
        If the file can't be opened, it is reset to the default settings.
        """
        
        print("An error with your save file has occured. Your save has been "
              "reset.")
        
        start_write()
        
        icon = DEFAULT_ICON
        
        game_continue("Game Icon Read", "")
        
    return icon


def game_icon_write(icon):
    """
    The icon_write function saves the users horse icon to the save file.
    """
    try:  
        money = game_money_read()
        
        speed = game_speed_read()
                
        width = game_width_read()
        
        height = game_height_read()
        
        with open("Save.txt", "w") as data:
                data.write(str
                           (f"{money}, {icon}, {speed}, {width}, {height}"))
                
    except:
        print("An error with your save file has occured. Your save has been "
              "reset.")
        
        start_write()
        
        game_continue("Game Icon Write", "")
        
def game_speed_read():
    """
    The money_read_read function is used to save the game speed the user has
    set to the save file.
    """
    
    try:
        with open("Save.txt", "r") as data:
            """
            This part splits the save file into separate parts and selects the
            necessary part.
            """
            
            save = data.read()
                    
            save = save.split(", ")
                    
            user_speed = float(save[2])
    except:
        """
        If the file can't be opened, it is reset to the default settings.
        """
        
        print("An error with your save file has occured. Your save has been "
              "reset.")
        
        start_write()
        
        user_speed = DEFAULT_GAME_SPEED
        
        game_continue("Game Speed Read", "")
        
    return user_speed


def game_speed_write(speed):
    """
    The game_speed_write function is used to save the users preference for
    the screen width.
    """
    
    try:
        money = game_money_read()
        
        icon = game_icon_read()
                     
        width = game_width_read()
        
        height = game_height_read()
        
        with open("Save.txt", "w") as data:
                data.write(str
                           (f"{money}, {icon}, {speed}, {width}, {height}"))
                
    except:
        print("An error with your save file has occured. Your save has been "
              "reset.")
        
        start_write()
        
        game_continue("Game Speed Write", "")


def game_width_read():
    """
    The money_read function is used to save the game width the user has set to
    the save file.
    """
    
    try:
        with open("Save.txt", "r") as data:
            """
            This part splits the save file into separate parts and selects the
            necessary part.
            """
            
            save = data.read()
                    
            save = save.split(", ")
                    
            width = int(save[3])
                        
    except:
        """
        If the file can't be opened, it is reset to the default settings.
        """
        
        print("An error with your save file has occured. Your save has been "
              "reset.")
        
        start_write()
        
        width = DEFAULT_GAME_WIDTH
        
        game_continue("Game Width Read", "")
        
    return width


def game_width_write(width):
    """
    The game_speed_write function is used to save the users preference for
    the screen width.
    """
    try:
        money = game_money_read()
        
        icon = game_icon_read()
        
        speed = game_speed_read()
        
        height = game_height_read()
        
        with open("Save.txt", "w") as data:
                data.write(str
                           (f"{money}, {icon}, {speed}, {width}, {height}"))
                
    except:
        print("An error with your save file has occured. Your save has been "
              "reset.")
        
        start_write()
        
        game_continue("Game Width Write", "")


def game_height_read():
    """
    The money_read function is used to save the game height the user has set 
    to the save file.
    """
    try:
        with open("Save.txt", "r") as data:
            """
            This part splits the save file into separate parts and selects the
            necessary part.
            """
            
            save = data.read()
                    
            save = save.split(", ")
                    
            height = int(save[4])
                        
    except:
        """
        If the file can't be opened, it is reset to the default settings.
        """
        
        print("An error with your save file has occured. Your save has been "
              "reset.")
        
        start_write()
        
        height = DEFAULT_GAME_HEIGHT
        
        game_continue("Game Height Read", "")
        
    return height


def game_height_write(height):
    """
    The game_speed_write function is used to save the users preference for
    the screen height.
    """
    
    try:
        money = game_money_read()
        
        icon = game_icon_read()
        
        speed = game_speed_read()
        
        width = game_width_read()
        
        with open("Save.txt", "w") as data:
                data.write(str
                           (f"{money}, {icon}, {speed}, {width}, {height}"))
                
    except:
        print("An error with your save file has occured. Your save has been "
              "reset.")
        
        start_write()
        
        game_continue("Game Height Write", "")

def game_stats_read():
    try:
        winners = []

        with open('Stats.txt', "r") as data:
            for line in data:
                winners.append(line.strip())
                
    except:
        print("An error with your stats file has occured.")
        
        game_continue("", "")
                
    return winners
            
        
def game_stats_write(winner):
    try:
        winners = []
        
        with open("Stats.txt", "a") as data:
            data.write(str(f"{winner}\n"))
    except:
        print("An error with your stats file has occured.")
        
        game_continue("Game Stats Write", "")
        
        print("")


def game_stats_reset():
    height = game_height_read()
    
    try:
        with open("Stats.txt", "w") as data:
                data.write("")
                
        height_spacer()
        
        game_continue_full("Settings", "Data successfully reset.")
            
    except:
        height_spacer()
            
    height_spacer()
    
    
def game_continue(footer, messege):
    """
    The game_continue function is used to put a break between messeges.
    """
    
    while True:   
        if messege != "":
            print(messege)
            
        try:
            
            
            choice = int(input("(type the integer 1 to continue.): "))
            
            assert choice == 1
            
            break
            
        except:
            height_spacer()
            
            if footer != "":
                print(width_spacer("|"))

                print(header)

                print(width_spacer("|"))
                
                print("")
            
def game_continue_full(header, messege):
    """
    The game_continue_full function is used to handle invalid inputs.
    """
    
    if header != "":
                print(width_spacer("|"))

                print(header)

                print(width_spacer("|"))
                
                print("")
                
    while True:   
        if messege != "":
            print(messege)
            
        try:
        
            choice = int(input("(type the integer 1 to continue.): "))
            
            assert choice == 1
            
            break
            
        except:
            height_spacer()
            
            if header != "":
                print(width_spacer("|"))

                print(header)

                print(width_spacer("|"))
                
                print("")
            
            
                
def width_spacer(spacer):
    width = game_width_read()
    """
    The spacer function is used to to have a character fill the screen width.
    """

    return spacer * width

def height_spacer():
    height = game_height_read()
    
    print("\n" * height * 3)
   
   
def screen_size():
    """
    the settings function lets the user calibrate their screen size and change
    the speed of the game.
    """
    
    print("")
    
    print("The following box should fit on your screen.")
    height = game_height_read()
    
    width = game_width_read()
    
    for number in range(height):
        if number == 0 or number == height - 1:
            print(width_spacer("-"))
        else:
            print("|", " " * (width - 4), "|")
                
    height_spacer()
    

def settings():
    height = game_height_read()
    
    height_spacer()

    while True:
        print(width_spacer("|"))

        print("Settings")

        print(width_spacer("|"))
        
        print("")
            
        try:
            print("What setting would you like to change?")
            choice = float(input("(Enter the integer 1 to change the game"
            " speed, 2 to change the game width, 3 to change the game "
            "height, 4 to reset the horse statistics, or 5 to exit the "
            "settings.): "))
            
            assert choice >= 1 and choice <= 5
            
            break
        
        except:
            height_spacer()
                    
            game_continue_full("Settings", "That was an invalid input")
                    
            height_spacer()

    if choice == 1:
        while True:
            height_spacer()

            print(width_spacer("|"))

            print("Settings")

            print(width_spacer("|"))

            print("")
            
            try:
                print("what would you like the game speed to be? The "  
    f"default game speed is {DEFAULT_GAME_SPEED}, the recommended range "
    f"is between {DEFAULT_GAME_SPEED /2} and {DEFAULT_GAME_SPEED * 2}.")
                choice = float(input("(enter a number greater than 0): "))
                
                assert choice > 0
                
                break
            
            except:
                height_spacer()
                    
                game_continue_full("Settings", "That was an invalid input")
                    
                height_spacer()
        
        game_speed_write(choice)
        
        height_spacer()
        
        print(width_spacer("|"))

        print("Settings")

        print(width_spacer("|"))
        
        print("")
        
        game_continue_full("Settings", f"The game speed is now {choice}.")
        
        height_spacer()
        
    elif choice == 2:
        while True:
            height_spacer()
        
            print(width_spacer("|"))

            print("Settings")

            print(width_spacer("|"))
            
            print("")
            
            try:
                print("What would you like the game width to be? the "
          f"default is {DEFAULT_GAME_WIDTH}")
                
                choice = int(input("(enter an integer  of "
                                   f"{DEFAULT_GAME_WIDTH / 4:.0f} "
                                    "or greater): "))
                
                assert choice >= DEFAULT_GAME_WIDTH / 4
                
                break
            except:
                height_spacer()
                    
                game_continue("Settings", "That was an invalid input")
                    
                height_spacer()

        game_width_write(choice)
        
        width = choice
        
        height_spacer()
        
        game_continue_full("Settings", f"The game width is now {choice}.")
        
        height_spacer()
        
        screen_size()
        
        height_spacer()
        
    elif choice == 3:
        while True:
            height_spacer()
            
            print(width_spacer("|"))

            print("Settings")

            print(width_spacer("|"))
            
            print("")
            
            try:
                print("What would you like the game height to be? the "
          f"default is {DEFAULT_GAME_HEIGHT}")
                
                choice = int(input("(enter an integer of "
                                   f"{DEFAULT_GAME_HEIGHT / 4:.0f} "
                                   "or greater): "))
                
                assert choice >= DEFAULT_GAME_HEIGHT / 4
                
                break
                
            except:
                height_spacer()
                
                game_continue("Settings", "That was an invalid input")
                
                height_spacer()
        
        game_height_write(choice)
        
        width = choice
        
        height_spacer()
                
        game_continue("Settings", f"The game width is now {choice}.")
                
        height_spacer()
        
        screen_size()
        
        height_spacer()
        
    elif choice == 4:
        height_spacer()
        
        while True:
                try:
                    print(width_spacer("|"))

                    print("Settings")

                    print(width_spacer("|"))
                    
                    print("")
                    
                    print(
                        "would you like the reset the horse statistics data?") 
                    
                    choice = int(input("(type the integer 1 to cancel, or 2 "
                                       "to reset data.):")) 
                    
                    assert choice >= 1 and choice <= 2
                    
                    break
                
                except:
                    height_spacer()
                    
                    game_continue("Settings", "That was an invalid input")
                    
                    height_spacer()
                
                height_spacer()
        
        if choice == 2:
            game_stats_reset()
            
            height_spacer()
    
        else:
            height_spacer()
    
    
def game_intro():
    """
    The game_intro function is used to introduce the user to the wonderful
    world of virtual horse racing.
    """
    
    start_write()
    
    height = game_height_read()
    
    height_spacer()
    
    game_continue_full("Intro",
                       "It looks like its your first time here, Lets go over "
                       "the basics.")
                    
    height_spacer()
    
    print(
    
    game_continue_full("Intro", "in Virtual horse racer you will be to select"
        " the number of horses you wish to race, the horse you wish to bet on"
        ", and the amount you wish to bet."))
                    
    height_spacer()
    
    icon = game_icon_read()
    
    game_continue_full("Intro", "The race will then start and the first horse"
    f", represented by the {icon} icon, to reach the end of the track wins. "
    "You will win your bet times the number of horses in the race minus a "
    f"{HOUSE_EDGE * 100:.0f}% transaction fee.")
                    
    height_spacer()
            
    game_continue_full("Intro", f"Heres ${DEFAULT_MONEY} to get you started, "
                  "now get out there!")


def barn():
    """
    The barn function is used to let the user select their horse's icon. This
    is done by printing the skins and letting the user select which one they
    would like to use.
    """
     
    width = game_height_read()
    
    height = game_height_read()
    
    height_spacer()
   
    SKINS = ("*", "^", "]", "}", ">")
 
    
    print("")
        
    while True:
        """
        Gets the users choice for what horse they wish to select or if they
        want to exit the shop.
        """
        
        try:
            print(width_spacer("|"))
    
            print("Jonas' Barn")
            
            print(width_spacer("|"))
            
            print("")
            
            icon = game_icon_read()
                    
            for number, skin in enumerate(SKINS):
                """
                This part prints each possible icon, their number, and if the
                user has selected it.
                """
                
                if icon == skin:
                    selected = "- selected"
                else:
                    selected = ""
                    
                print("\t#"
                f"{number + 1} -- {skin} {selected}")
            
            print("")
            
            print("What horse icon would you like to use?")
            
            choice = int(input("(Enter the number of the horse you wish to"
            f" select to select it or {number + 2} to exit.): "))
            
            assert choice >= 1 and choice <= number + 2
            
            break
        except:
            height_spacer()
                    
            game_continue_full("Jonas' Barn", "That was an invalid input")
                    
            height_spacer()
    
    if choice != number + 2:
            icon = SKINS[choice -1]
            
            game_icon_write(icon)
            
            height = game_height_read()
            
            height_spacer()
            
            print(width_spacer("|"))
    
            print("Jonas' Barn")
            
            print(width_spacer("|"))
            
            print("")
            
            game_continue("Jonas' Barn",
                          f"You have selected to use {SKINS[choice -1]} as "
                          "the horse icon.")
            
            height_spacer()
    
    if choice == number + 2:
        
        valid = True
        
        height_spacer()
        
        game_continue("Jonas' barn", "thanks for stopping by")
        
        height_spacer()
    
    
def game_start():
    width = game_width_read()
    
    height = game_height_read()
    
    """
    The game_start function gets the infromation that the game needs to be
    played, this includes the number of horses, the horse to bet on, and the
    amount to bet.
    """
    if (height - 3) /2  <= 99:
        """
        This part caps the maximum number of horses at 99. This is because
        there is only room for 2 digits to be displayed.
        """
        max_horses = int(((height - 3) /2) //1)
    
    else:
        max_horses = 99

    while True:
         print(width_spacer("|"))
    
         print("Hemmett Raceway")
    
         print(width_spacer("|"))
         
         print("")
         
         print("Please select the number of horses you would like to race.")
         
         try:
            horse_quantity = int(input(
                f"(Select an integer between 2 and {max_horses}.): "))
            
            assert horse_quantity >= 2 and horse_quantity <= max_horses
            
            break
        
         except:            
            height_spacer()
                    
            game_continue_full("Hemmett Raceway", "That was an invalid input")
                    
            height_spacer()
                    
    horses = horse_assignment(horse_quantity)
    
    while True:
        height_spacer()
        
        print(width_spacer("|"))
    
        print("Hemmett Raceway")
    
        print(width_spacer("|"))
        
        print("")
        
        for horse in range(horse_quantity):
                number_length = str(horse + 1)
                
                print(f"\t#{horse + 1} {'-' * (3 - len(number_length))} "
                      f"{horses[horse][0]}")
                """
                This part prints the horses name and number
                """
        try:
            print("")
            print("Type a horse's number to select your horse.")
            
            horse_selection = int(input(
                f"(Select an integer between 1 and {horse_quantity}.): "
                ))
                
            assert horse_selection >= 1 and horse_selection <= horse_quantity
            
            break
        
        except:                
            height_spacer()
                        
            game_continue_full("Hemmett Raceway", "That was an invalid input")
                        
            height_spacer()
                                
    height_spacer()
     
    while True:
        print(width_spacer("|"))
    
        print("Hemmett Raceway")
    
        print(width_spacer("|"))
        
        print("")
        
        try:
            money = game_money_read()

            print("Please select the amount of money you'd like"
                f" to bet on {horses[horse_selection -1][0]}"
                f". Your balance is ${money:,.2f}.")

            bet = int(input(
                f"(Enter a number between 0 and {money:,.2f}.): "))
                    
            assert bet > 0 and bet <= money
            
            break
                
        except:            
            height_spacer()
                    
            game_continue("", "That was an invalid bet")
                    
            height_spacer()
                    
    money -= bet
                
    game_money_write(money)
                
    return horses, horse_selection, bet
        
    
def horse_assignment(horse_quantity):
    """
    The horse assignment function gets the data for the horses in the race.
    """
    
    names_use = NAMES.copy()
    
    horses = []
        
    for number in range(horse_quantity):
                
        name_assign = names_use.pop(random.randint(0, (len(names_use) -1)))

        speed = random.randint(1, 6)

        horses.append([name_assign, speed, 0, 0])
        """
        This part gives the horse a name, a speed, a spot for it's distance
        and gives a spot for the number of turns it took to complete the race
        An example horse would look like ["Jonas", 6, 0, 0].
        """

    return horses
   
   
def play_game(horses, horse_selection):
    """
    The play_game function simulates the horse race.
    """
    
    width = game_width_read()
    
    height = game_height_read()
    
    height_spacer()
    
    game_continue_full("Hemmett Raceway", "Are you ready?")
                
    height_spacer()
    
    icon = game_icon_read()
    
    game_speed = game_speed_read()
    
    racing = True
    
    finished = 0
    
    turns = -3
    
    while racing:
        if finished < len(horses):
            """
            This part checks to see if the number of horses that have finished
            the race is less than the number of horses in the race. If the
            number of horses that have finished the race is equal to the
            number of horses competing the race is over.
            """
            print(width_spacer("|"))
            
            print("Hemmett Raceway - ", end ="")
            
            if turns >= 0:
                """
                If the turns are negative that means the countdown is active.
                The time until the race starts is printed
                """
                
                print(f"{turns * game_speed + 1:.0f}s")
                
            else:
                print(f"The race starts in {turns * -1 * game_speed:.0f}s")
                
            print(width_spacer("|"))

                
            """
            This part prints the raceway logo at the top of the screen.
            """
            
            for horse in range(len(horses)):
                """
                This code is executed for every horse in the race.
                """
                
                print(width_spacer("-"))
                """
                Prints a separator between each horses track.
                """
                                
                print("#", horse + 1, "-" * (3 - len(str(horse + 1))),
                      horses[horse][0],(" " * (8 - len(horses[horse][0]))),
                      "|", end = "")
                
                """
                This part Prints the horses number and name.
                """
                if turns >= 0:
                    """
                    This part moves the horses if the turn increment is 0 or
                    greater. A negative number means the countdown is
                    happening.
                    """
                    
                    if horses[horse][3] == 0:
                        """
                        This part checks to see if a horse has finished the
                        race. This is done by checking to see if the horse
                        has a value for the number turns of it took to
                        complete the race.
                        """
                        
                        if horses[horse][2] > (width - 20):
                            """
                            This parts checks to see if the horse has passed
                            the finished line. This is done by seeing if the
                            distance the horse has travled is greater than the
                            length of the race track. If the horse has
                            finsihed the race, the horse is assigned the
                            number of turns it took to complete the race and
                            the number of horses that have finsihed the race
                            is incremented by one.
                            """
                            
                            print("")
                                
                            horses[horse][3] = turns
                                
                            finished += 1

                        else:
                            """
                            If the horse as not crossed the finish line, the
                            number of spaces the horse has moved is printed
                            along with the horse.
                            """
                            print(" " * horses[horse][2] , icon)
                    else:
                        print("")
                            
                    if horses[horse][3] == 0:
                        """
                        If the horse has not finished the race, it is moved
                        foward its speed plus a random number. This lets
                        some horses move faster than others while still having
                        the winner be random.
                        """
                        
                        horses[horse][2] += horses[horse][1] +\
                                            random.randint(0, 5)
                else:
                    print("")
            turns +=1
            """
            This part increments the number of times the horses have moved
            """
            
            print(width_spacer("-"))
            """
            Thisp part prints a separator between each horse
            """
            
            time.sleep(game_speed)
            """
            This part waits a fixed amount of time before refreshing the
            screen
            """
        
            height_spacer()
            """
            This part prints a blank space between each screen refresh
            """
            
        else:
            racing = False
        
    return horses
        
        
def game_end(horses, horse_selection, bet):
    """
    The game_end function calculates and displays the winner of the race.
    """
    
    lowest = horses[0][3]
    
    tied = []
    
    winner = 0

    for horse in range(len(horses)):
        """
        This part finds the horse that took the least amount of turns to
        complete the race. If two horses are tied, a random winner is
        picked.
        """

        if horses[horse][3] < lowest:
            lowest = horses[horse][3]
            
            winner = horse
        
        elif horses[horse][3] == lowest:
            tied.append(horse)
            
    if tied:
        winner = tied[random.randint(0, (len(tied) - 1))]
        
    
    game_stats_write(horses[winner][0])
    
    print("")
    
    print(width_spacer("|"))
    
    print("Hemmett Raceway")
    
    print(width_spacer("|"))
    
    print("")
    
    print("The race has finished!")
    
    game_continue("", "")
    
    height = game_height_read()
    
    height_spacer()
    
    print(width_spacer("|"))
    
    print("Hemmett Raceway")
    
    print(width_spacer("|"))
    
    print("")
    
    print(f"Horse #{winner + 1} going by the name {horses[winner][0]} "
    "has won the race!")
    """
    This part prints the winner of the race and their number.
    """
    
    print("")
    
    if winner + 1 == horse_selection:
        """
        This part gives you money if your horse won the race. The payout is
        your bet times the amount of horses in the race minus a ten percent
        fee.
        """
        
        money = game_money_read()
        
        money += (bet * len(horses)) * (1 - HOUSE_EDGE)
        
        game_money_write(money)
        
        print(f"You won "
            f"${(bet * len(horses)) * (1 - HOUSE_EDGE):.2f}."
            f" Your balance is now ${money:,.2f}.")
        
    else:
        money = game_money_read()
        
        print(f"Your balance is now ${money:,.2f}.")
           
    game_continue("", "")
    
    height_spacer()
    
    
if __name__ == "__main__":
    try:
        """
        This part checks to see if the user has played before. This is done by
        checking to see if a save file exists.
        """
        
        with open("Save.txt", "r") as _:
            None
        
    except:
        game_intro()
    
    height = game_height_read()
    
    height_spacer()

    
    playing = True
    
    while playing:
        money = game_money_read()
        
        if money < 1:
            """
            This part gives you money to keep going if you go run out of
            money.
            """
            
            print("Looks like you have gone broke, "
            "heres $1 to keep you going.")
        
            game_money_write(1)
            
            print("")

        while True:
            print(width_spacer("|"))
        
            print("Virtual Horse Racer")
        
            print(width_spacer("|"))
    
            print("")
            """
            This part lets the user choose what they want to do.
            """
            
            try:           
                print("What would you like to do?")
                
                choice = int(input("(type the integer 1 to play, 2 to select "
                "your horse icon, 3 for settings, or 4 to exit.): "))
                
                assert choice >= 1 and choice <= 5
                
                break
                
            except:
                height_spacer()
                    
                game_continue_full("Virtual Horse Racer", "That was an invalid input")
                    
                height_spacer()

        
        if choice == 1:
            """
            This part runs the three parts of the game. First the settings for
            the race is determined by the users input, then the game is ran,
            then the winner is determined.
            """
             
            height = game_height_read()
            
            height_spacer()
            
            horses, horse_selection, bet = game_start()
            
            horses = play_game(horses, horse_selection)
            
            game_end(horses, horse_selection, bet)
        
        elif choice == 2:
            barn()
            
        elif choice == 3:
            settings()
            
        else:
            playing = False

    height_spacer()
    
    print(width_spacer("|"))

    print("Virtual Horse Racer")

    print(width_spacer("|"))
    
    print("")
    
    print("I hope to see you again soon!")