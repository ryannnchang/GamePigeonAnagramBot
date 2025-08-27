
def find_words(letters):
  output = []

  letters_to_use = list(letters)

  file = open("letters7.txt", "r")

  for word in file:
      word = list(word)
      word.pop()

      counter = 0
      temp_letters = letters_to_use.copy()

      for i in word:
         total_length = len(word)
         
         if i in temp_letters:
            temp_letters.remove(i)
            counter += 1
          
      if counter == total_length:
         output.append("".join(word))
        
  file.close()
  return output
  
def sort_words(words):
   length = len(words) - 1
   sorted = False

   while sorted == False:
      sorted = True

      for i in range(0, length):
         if len(words[i]) < len(words[i+1]):
            words[i], words[i+1] = words[i+1], words[i]
            sorted = False

   return words
