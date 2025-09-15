# TODO: Implement the main program logic here
# Import your functions from src/introduction, src/findaverage, and src/comparetoavg
# Call these functions accordingly in the main() function
from introduction import introduction
from findaverage import findaverage
from comparetoavg import comparetoavg 

def main():
    introduction()  
    num_sets = 0

    while num_sets < 10:
        try:
            print (" Enter three integers separated by spaces (or '444 444 444' to quit):")
            user_input = input().strip().split()
            
            #Make sure only 3 values are entered 
            if len(user_input) != 3:
                print('Please enter exactly three integers!')
                continue

            #Convert the 3 input strings into a an integer 
            num1, num2, num3 = map(int, user_input)

            #check for the special combination to end it early
            if (num1, num2, num3 ) == (444, 444, 444):
                print('Special combination entered - ending!')
                break
            
            #Calculate the average
            avg = findaverage(num1, num2, num3)
            print(f"The average is {avg:.3f}")

            #Compare each number to the average
            comparetoavg(num1, num2, num3, avg)

            num_sets += 1

        except ValueError:
            print('Invalid input. Please enter a valid integers.')
    print (f'Total sets processed: {num_sets}')
                

if __name__ == "__main__":
    main()
