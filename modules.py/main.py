from input  import score_input
from logic  import checker
from output import final_results
def main():
    score = score_input()
    result = checker(score)
    final_results(score, result)
if __name__ == "__main__":
    main()    
    