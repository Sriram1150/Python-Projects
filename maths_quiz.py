import random

def generate_question():
    num1 = random.randint(1, 10)
    num2 = random.randint(1, 10)
    operator = random.choice(['+', '-', '*'])
    
    if operator == '+':
        answer = num1 + num2
    elif operator == '-':
        answer = num1 - num2
    else:
        answer = num1 * num2
    
    return f"{num1} {operator} {num2}", answer

def maths_quiz():
    score = 0
    for _ in range(5):
        question, answer = generate_question()
        user_answer = int(input(f"What is {question}? "))
        
        if user_answer == answer:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong! The correct answer is {answer}.")
    
    print(f"Your final score is {score}/5.")
    