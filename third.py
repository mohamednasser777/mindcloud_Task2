import random
import string

while True :
 l=int(input("length:"))
 if l < 7 :
  print("password is  too  short! min 7 characters")

 elif l>20 :
  print("password is  too  long! max 20 characters")
 else :break

random_string = (
    random.choice(string.ascii_uppercase) +
    random.choice(string.ascii_lowercase) +
    random.choice(string.digits) +
    random.choice(string.punctuation)
)
remainingL=l-len(random_string)
chars=(
 string.ascii_lowercase +
 string.ascii_uppercase +
 string.digits +
 string.punctuation
)
random_string += ''.join(random.choices(chars, k=remainingL))
random_string=''.join(random.sample(random_string,len(random_string)))
print(random_string)
    