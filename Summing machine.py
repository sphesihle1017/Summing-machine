def summing_machine():
    total = 0
    while True:
        user_input = input("Enter a number  (or 's' to finish): ").lower()
        
        if user_input.lower() == 's':
            print("Exiting the program. You entered 's'")
            return(f"Total sum: {total}")
        elif user_input.isdigit():
            total += int(user_input)
            print(f"total: {total}")

        elif user_input != 's' or user_input.isdigit():
            print("Exiting the program. You entered invalid number")
        else:
            print("Invalid input.")
            
           

def main():
    print(summing_machine())  

if __name__ == "__main__":  
        main()         
