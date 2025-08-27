import output
import sorting
import time

def main():
  user_input = str(input("Enter Letters: "))
  time.sleep(5)
  
  print("starting!")
  words = sorting.find_words(user_input)
  sorted_words = sorting.sort_words(words)
  print(sorted_words)
  
  output.clicking_words(sorted_words, user_input)

main()
  
