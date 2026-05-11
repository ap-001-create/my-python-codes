cut_off = 50        
def checker(score):
    if score == cut_off or score > cut_off:
        # print("You Passed !")
        return "You passed !"
    else :
        # print("You Failed !") 
        return "You failed !" 