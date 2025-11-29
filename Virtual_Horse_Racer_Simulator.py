"""
Jonas Hemmett and Bea Saenger
Johannes.Hemmett@UVM.EDU and Bea.Saenger@UVM.EDU
CS 1210
"""

import random
import Virtual_Horse_Racer as vhr

def mass_race_calculate():
    """
    The mass_race_calculate function simulates a specified number of races.
    """
    
    while True:
            try:
                print(vhr.width_spacer("|"))
                
                print("Virtual Horse Racer - Simulator")
                
                print(vhr.width_spacer("|"))
                
                print("")
                
                print("How many races would you like to simulate?")
                
                choice = int(
                    input("(Enter an integer equal to 1 or greater.):"))
                    
                assert choice >= 1
                
                break 
            except:
                vhr.height_spacer()
                    
                vhr.game_continue_full("That was an invalid input")
                    
                vhr.height_spacer()
               
    for number in range(choice):
        """
        This part simulates races by randomly selecting names from the
        NAMES list.
        """
        
        winner = NAMES[random.randint(0, (len(NAMES) - 1))]
        
        vhr.game_stats_write(winner)
        
        vhr.height_spacer()
        
        percent_complete = (number + 1) / choice
        
        percent_complete_scaled = int(((percent_complete * 100) /\
                                   (100/width)) // 1)
        
        print(f"{percent_complete:.2%} complete.")
        
        print(vhr.width_spacer("-"))
        
        print("|" * percent_complete_scaled)
        
        print(vhr.width_spacer("-"))
        """
        This part shows a progress bar along with the percent of  
        races the simulation has completed.
        """
        
    vhr.height_spacer()
    
    vhr.game_continue_full("Virtual Horse Racer - Simulator",
                      "Simulation complete.")
                
    vhr.height_spacer()


if __name__ == "__main__":
    width = vhr.game_width_read()
    
    height = vhr.game_height_read()
    
    NAMES = vhr.NAMES
    
    vhr.height_spacer()

    running = True

    while running:    
        while True:
                try:
                    print(vhr.width_spacer("|"))
        
                    print("Virtual Horse Racer - Simulator")
        
                    print(vhr.width_spacer("|"))
                    
                    print("")
                        
                    print("What would you like to do?")                        
                    choice = int(
                        input("(type the number 1 to simulate races, 2 to "
                              "reset data, or 3 to exit.): "))
                        
                    assert choice >= 1 and choice <= 3
                    
                    break
                
                except:
                    vhr.height_spacer()
                    
                    vhr.game_continue_full("Virtual Horse Racer - Simulator",
                                      "That was an invalid input")
                    
                    vhr.height_spacer()
            
        
        if choice == 1:          
            vhr.height_spacer()
        
            mass_race_calculate()
        
        elif choice == 2:
            vhr.height_spacer()
            
            while True:
                print(vhr.width_spacer("|"))
    
                print("Virtual Horse Racer - Simulator")
    
                print(vhr.width_spacer("|"))
                
                print("")
                
                try:
                    print(
            "would you like the reset the horse statistics data?") 
                    
                    choice = int(input("(type the integer 1 to cancel, or 2 "
                                       "to reset data.):")) 
                    
                    assert choice >= 1 and choice <= 2
                    
                    break
                
                except:
                    vhr.height_spacer()
                    
                    vhr.game_continue_full("Virtual Horse Racer - Simulator",
                                      "That was an invalid input.")
                    
                    vhr.height_spacer()
                
                vhr.height_spacer()
                
            if choice == 1:
                vhr.height_spacer()
                
                vhr.game_continue_full("Virtual Horse Racer - Simulator",
                                  "Reset cancled.")
                
                vhr.height_spacer()
                
            if choice == 2:
                vhr.game_stats_reset()
                
                vhr.height_spacer()
                
        else:
            running = False
          
    vhr.height_spacer()
    
    print(vhr.width_spacer("|"))
    
    print("Virtual Horse Racer - Simulator")
    
    print(vhr.width_spacer("|"))
    
    print("")
    
    print("I hope to see you again soon!")       