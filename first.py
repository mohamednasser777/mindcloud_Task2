def addition(x,y):
    return x+y
def subtraction(x,y):
    return x-y
def multiplication(x,y):
    return x*y
def division(x,y):
    if y==0:
        print("dividing by zero is imposibile")
        return 0
    return x/y
def power(x,y):
    ans=x
    for i in range(y-1):
        ans*=x
    return ans    

responses = {
    "hello": "Hi there!",
    "how are you": "I'm doing well, thank you!",
    "what is the capital of Egypt": "the capital of Egyot is Cairo",
    "who  invented the first lamp": "Thomas Edison",
    "what is the capital of palestine": "the capital of palestine is Al Quds of coure!",
    "bye": "Goodbye!"
}

operations={
    "plus" :addition,
    '+' :addition,
    "add":addition,
    
    "subtract" :subtraction,
    "minus" :subtraction,
    '-':subtraction,

    "multiply" :multiplication,
    "times" : multiplication,
    '*' : multiplication,

    "divide" :division,
    "over" :division,
    "power":power
}
user_data = {"name": None}
print("hello :) ")
print("I am shatgpt , ready to help  you ! ")

while True:
    user_input = input("You: ").lower().strip()
    
    if user_input == "bye" or user_input=="see you later":
        print(" Goodbye!")
        break
    
    if "my name is" in user_input:
        name = user_input.split("my name is")[-1].strip()
        if user_data["name"] is None:
            user_data["name"] = name
            bot_reply = f"Nice to meet you, {name}!"
        else:
            bot_reply = f"I already know you, {user_data['name']}!"
        print("Bot:", bot_reply)
        continue

    # Math handling here
    for op in operations:
        if op in user_input:
            numbers = [int(n) for n in user_input.split() if n.isdigit()]
            if len(numbers) == 2:
                result = operations[op](numbers[0], numbers[1])
                print(f" The result is {result}")
            else:
                print(" Please provide exactly two numbers.")
            break
    else:  
        if user_input in responses:
            bot_reply = responses[user_input]
        else:
            bot_reply = "Sorry, I don't know that yet."
        print("Bot:", bot_reply)




    
