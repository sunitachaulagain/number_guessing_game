import random

class GuessingGame:
    def __init__(self):
        self.secret_number = random.randint(1,100)
        self.attempt = 0
        
    def play(self):
        print("Guess the number between 1-100")
        
        while True:
            user_guess = int(input("Enter your guess!!!!!!!"))
            if not 1 <= user_guess <= 100:
                print("Guess must be between 1 and 100")
                continue
            
            self.attempt += 1
            
            if user_guess > self.secret_number:
                print("The number you guessed is higher than the secret number")
            elif user_guess < self.secret_number:
                print("The number you guessed is lower than the secret number")  
            else:
                print(f"Correct! you guessed {user_guess}, which is correct number in {self.attempt} attempt")
                break
        
game = GuessingGame()
game.play()                 
            