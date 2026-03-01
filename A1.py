with open("Codingal.txt", "w") as file:
  file.write("Codingal is a platform for learning coding.")
file.close()

with open("Codingal.txt", "r") as file:
    data = file.readlines()
    print("Words in this file are:")
    for line in data:
        words = line.split()
        print(words)
file.close()