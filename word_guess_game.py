import random
print("Hello")
name=input("What is your name:")
print("Oh nice name",name)
print("So we are playing a game where you can guess the word.")
print("You will get 12 chances to guess the word")
words=("sing","ball", "play", "potato", "tire", "skin", "joke", "November", "Hyphen", "venue", "logitech", "copilot" )

word=random.choice(words)
input_count=0
total_word=len(word)
middle_letter=0

def middle_word(middle_letter):
 if total_word%2==0:
  index=total_word/2
  middle_letter=word[(index)]

 else:
  index=(total_word-1)/2
  middle_letter=word[(index)]
 return middle_letter 
 
while input_count<=12:
 if input_count<=12:
  guess=(input("Enter your guess here (if not intrested type exit):"))
  
  if guess==word:
   print("Amazing! You got it right")
   break
 
  elif guess=='exit':
   break 

  else: 
   if input_count == 0:
    total_words=len(word)
    print("Hint1: Total number of letters in your word is:", total_words)
    
   elif input_count == 2:
    first_letter=word[0]
    print("Hint2: The first letter of your word is:",first_letter) 
    
   elif input_count == 3:
    last_letter=word[-1]
    print("Hint3: The last letter of your word is:",last_letter)
    
   elif input_count == 4:
    print("Hint4: The middle letter of your word is:",middle_word)  
 input_count+=1

else: 
  print("You've exceeded your chances to guess the word.")

print("The word was:",word) 
  
