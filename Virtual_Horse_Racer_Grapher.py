"""
Jonas Hemmett and Bea Saenger
Johannes.Hemmett@UVM.EDU and Bea.Saenger@UVM.EDU
CS 1210
"""

import statistics  
import matplotlib.pyplot as plt
import Virtual_Horse_Racer as vhr


def axis_splitter(winners_dictionary):
    """
    The axis_splitter function splits up each horse and their number of wins
    to the two lists representing the x and y axises.
    """

    x_axis = []

    y_axis = []

    x_axis_trim = []

    y_axis_trim = []
    """
    x_axis_trim and y_axis trim are the same as x_axis and y_axis except they
    don't contain any zero values. This is done because having zero values
    makes the chart look ugly.
    """
    
    for name in winners_dictionary:
        """
        Here the winners_dictionary is split into four lists containing x and
        y values. 
        """
        
        x_axis.append(name)
        
        y_axis.append(winners_dictionary[name])
        
        if winners_dictionary[name] != 0:
            """
            If a horse has zero wins, it is not added to the trimmed list.
            """
            
            x_axis_trim.append(name)
        
            y_axis_trim.append(winners_dictionary[name])
        
    return x_axis, y_axis, x_axis_trim, y_axis_trim
 
 
def stats():
    """
    The stats functions displays the statistics of the game. This includes
    The total number of games played, the mean number of wins, the median
    number of wins, the standard deviation for wins, the horse with the most
    wins, and the horse with the least wins.
    """
    
    width = vhr.game_width_read()
    
    height = vhr.game_height_read()
    
    vhr.height_spacer()
    
    print(vhr.width_spacer("|"))
    
    print("Virtual Horse Racer - Race Statistcs")
    
    print(vhr.width_spacer("|"))
    
    print("")
    
    winners_dictionary = winners_dictionary_creator()
                
    print("Listed below is the name and number of wins for each horse")
    
    print("")
    
    printing = True
    
    for number, name in enumerate(winners_dictionary):
        """
        This part prints every horses name and wins.
        """
        
        if printing:
            print(f"{name} {'-' * (8 - len(name))} "
                  f"{winners_dictionary[name]:,}")
             
            if not (number + 2) % (height - 1):
                """
                If the number being displayed is divisible by the height minus
                one then a break is put in. This is because list of horses
                would fill up more space than is available on the screen if
                no breaks where there.
                """
                
                while True:
                        try:
                            print("")
                            
                            choice = int(input("(type the integer 1 to "
                                               "continue or 2 to skip.): "))
                            
                            assert choice >= 1 and choice <= 2
                            
                            break
                            
                        except:
                             vhr.height_spacer()
                    
                             vhr.game_continue_full(
                                 "Virtual Horse Racer - Race Statistcs",
                                 "That was an invalid input")
                            
                             vhr.height_spacer()
                             
                             print(vhr.width_spacer("|"))
    
                             print("Virtual Horse Racer - Race Statistcs")
                                
                             print(vhr.width_spacer("|"))
                             
                             print("")
                             
                vhr.height_spacer()
                
                print(vhr.width_spacer("|"))
    
                print("Virtual Horse Racer - Race Statistcs")
                
                print(vhr.width_spacer("|"))
                
                print("")
                            
                if choice == 2:
                    printing = False
                    
    print("")
    
    vhr.game_continue("",
                      "Those are the statistics for each horse.")
    
    vhr.height_spacer()

    try:
        win_counter = []

        for name in winners_dictionary:
            win_counter.append(winners_dictionary[name])
            
        win_counter.sort()
        
    except:
        vhr.game_continue_full("Virtual Horse Racer - Grapher",
                          "The game data could not be processed.")
        
    print(vhr.width_spacer("|"))

    print("Virtual Horse Racer - Race Statistcs")
        
    print(vhr.width_spacer("|"))
                
    print("")
    
    try:
        total =  len(vhr.game_stats_read())
        
        if total == 1:
            """
            This part inserts an s if the total nubmer of games played is not
            one.
            """
            s = " has"
        
        else:
            s = "s have"
        
        print(f"A total of {total:,} race{s} been played.")
    except:
        game_continue_full("Virtual Horse Racer - Grapher",
                      "The mean could not be displayed")
        
    try:
        mean = statistics.mean(win_counter)
        
        if mean == 1:
            s = ""
        
        else:
            s = "s"
            
        print("")
        
        print(f"The mean number of wins for a horse is {mean:,.2f} win{s}.")
        
    except:
        game_continue("Virtual Horse Racer - Grapher",
                      "The mean could not be displayed.")
        
        print(vhr.width_spacer("|"))

        print("Virtual Horse Racer - Grapher")
        
        print(vhr.width_spacer("|"))

    try:    
        median = statistics.median(win_counter)
            
        if median == 1:
            """
            This part inserts an s if the median is not one.
            """
            
            s = ""
        
        else:
            s = "s"
            
        print("")
            
        print(f"The median number of wins for a horse is {median:,.2f} wins.")
    
    except:
        vhr.game_continue("Virtual Horse Racer - Grapher",
                          "The median could not be displayed")
    
    try:
        standard_deviation = statistics.pstdev(win_counter)
            
        if standard_deviation == 1:
            """
            This part inserts an s if the standard deviation is not one.
            """
            
            s = ""
        
        else:
            s = "s"
            
        print("")
            
        print(
            "The standard deviation for horse wins is "
            f"{standard_deviation:,.2f} win{s}.")
            
    except:
        vhr.game_continue(
            "Virtual Horse Racer - Grapher",
            "The standard deviation  could not be displayed")
   
    lowest = win_counter[0]
    
    if lowest == 1:
        """
        This part inserts an s if the lowest score is not one.
        """

        s = ""
    
    else:
        s="s"
        
    print("")
    
    print(
        f"the horse with the least amount of wins has {lowest:,.2f} win{s}.")
    
    highest = win_counter[-1]
    
    if highest == 1:
        """
        This part inserts an s if the highest is plural.
        """
        
        s = ""
    
    else:
        s="s"
    
    print("")
    
    print(f"the horse with the most amount of wins has {highest:,.2f} win{s}.")
    
    vhr.game_continue("","")
    
    vhr.height_spacer()
    
    
def winners_dictionary_creator():
    """
    The winners_dictionary_creator function creates a dictionary containing
    each horses' name and the number of wins they have.
    """
    
    NAMES = vhr.NAMES
    
    names_sorted = NAMES.copy()

    names_sorted.sort()

    winners = vhr.game_stats_read()
                    
    winners_dictionary ={}

    for name in names_sorted:
        winners_dictionary[name] = (0)
        
    for name in names_sorted:
        """
        This part increments the number of wins for each horse by one every
        time the horses name appears in the file containing the win data.
        """
        
        for winner in winners:
            if name == winner:
                winners_dictionary[name] += (1)
                
    return winners_dictionary


if __name__ == "__main__":
    height = vhr.game_height_read()
    
    width = vhr.game_width_read()
    
    vhr.height_spacer()
   
    running = True

    while running:    
        while True:
                try:
                    print(vhr.width_spacer("|"))
        
                    print("Virtual Horse Racer - Grapher")
        
                    print(vhr.width_spacer("|"))
                    
                    print("")
                        
                    print("What would you like to view?")
                                
                    choice = int(
                        input("(type the number 1 to view a bar graph, 2 to "
                              "view a pie graph, 3 to view statistics, or 4 "
                              "to exit.): "))
                        
                    assert choice >= 1 and choice <= 4
                    
                    break
                except:
                    vhr.height_spacer()
                    
                    vhr.game_continue_full("Virtual Horse Racer - Grapher",
                                      "That was an invalid input")
                    
                    vhr.height_spacer()
                    
        vhr.height_spacer()
          
        winners_dictionary = winners_dictionary_creator()

        x_axis, y_axis, x_axis_trim, y_axis_trim =\
                axis_splitter(winners_dictionary)
        
        if choice == 1:
            """
            This part displays a bar graph.
            """
            
            plt.bar(x_axis, y_axis, width = 0.75)

            plt.xticks(rotation = 90)
            
            plt.tight_layout()
                        
            plt.show()

        elif choice == 2:
            """
            This part displays a pie chart.
            """
            
            if x_axis_trim:
                """
                If there are only zero values a pie chart can not be
                displayed.
                """
                
                explode = []
                
                for number in y_axis_trim:
                    explode.append(0)
                                    
                plt.pie(y_axis_trim, explode, x_axis_trim, labeldistance=1,
                        rotatelabels = 90)
                
                plt.tight_layout()
                
                plt.show()
                      
            else:
                vhr.height_spacer()
                    
                print("")
                
                vhr.game_continue("Virtual Horse Racer - Grapher",
                                  "There is not enough data to display a pie "
                                  "chart.")
                
                vhr.height_spacer()
                    
        elif choice == 3:
            stats()
            
        else:
            running = False
            
    vhr.height_spacer()
    
    print(vhr.width_spacer("|"))

    print("Virtual Horse Racer - Race Grapher")
        
    print(vhr.width_spacer("|"))
                    
    print("")

    print("I hope to see you again soon!")      