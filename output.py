import time
import pyautogui

one = [583, 700]
two = [642, 700]
three = [694, 700]
four = [737, 700]
five = [807, 700]
six = [853, 700]

positions = [one, two, three, four, five, six]

def click_one():
  pyautogui.moveTo(positions[0][0], positions[0][1])
  pyautogui.click()

def click_two():
  pyautogui.moveTo(positions[1][0], positions[1][1])
  pyautogui.click()

def click_three():
  pyautogui.moveTo(positions[2][0], positions[2][1])
  pyautogui.click()

def click_four():
  pyautogui.moveTo(positions[3][0], positions[3][1])
  pyautogui.click()

def click_five():
  pyautogui.moveTo(positions[4][0], positions[4][1])
  pyautogui.click()

def click_six():
  pyautogui.moveTo(positions[5][0], positions[5][1])
  pyautogui.click()

def click_enter():
  pyautogui.moveTo(676, 546)
  pyautogui.click()
  

def clicking_words(words, letters):
  letters = list(letters)

  for i in words:

    for j in i:
      if j == letters[0]:
        click_one()
      elif j == letters[1]:
        click_two()
      elif j == letters[2]:
        click_three()
      elif j == letters[3]:
        click_four()
      elif j == letters[4]:
        click_five()
      elif j == letters[5]:
        click_six()
    
    click_enter()

## letters: thread
## words: [thread, read, ead, ate]