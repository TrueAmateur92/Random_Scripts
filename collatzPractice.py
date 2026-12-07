count = 0

def collatz(number):
    while True:
        if number ==1:
            break
        elif number % 2==0:
            number=number/2
            print(number)
            
        elif number % 2==1:
            number=3*number+1
            print(number)
           
try:
    figure=int(input("Enter a number: "))
    collatz_sequence=collatz(figure)
    print(f"Collatz sequence complete. Sequence length is {count}")
except ValueError:
    print("Invalid input! Please enter a number: ")
    figure=int(input('>> '))
    collatz_sequence=collatz(figure)
    print("Collatz sequence complete.")
    

