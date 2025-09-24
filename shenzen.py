
import random

text = open("shenzen_cleaned.txt").readlines()

for line in text:

  words = line.split(' ')
  random.shuffle(words)
  new_line = " ".join(words)
  # line = line.strip()
  # print(new_line)

  print(new_line.replace(' ', '_' * 100))
  # words = line.split(" ") # Separates the lines by an empty space, getting a list of words

# print(words)
