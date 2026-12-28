import random 
import time

OPERATOR = ["+","-","*"] # division will require a bit more prcise way
MAX_VALUE = 99
MIN_VALUE = 1
TOTAL_PROBLEMS = 20

def generate_problem():
    left = random.randint(MIN_VALUE, MAX_VALUE)
    right = random.randint(MIN_VALUE, MAX_VALUE)
    operator = random.choice(OPERATOR)
    expres = str(left) +  " " + operator + " " + str(right)
    answer = eval(expres)
    return expres, answer

wrong = 0 
input("Hit Enter to start...")
print("...........................")

start_time = time.time()

for i in range(TOTAL_PROBLEMS):
    expres, answer = generate_problem()
    while True:
        guess = input("Problem #" + str(i + 1) + ": " + expres + "=")
        if guess == str(answer):
            break
        wrong += 1

end_time = time.time()
total_time = round(end_time - start_time, 2 )
print("...........................")
print("Done.. You completed in", total_time, "seconds" )



