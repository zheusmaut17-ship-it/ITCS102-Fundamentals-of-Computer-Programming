song = True

while song:
    choice = input("Do you want to play or continue your favorite music? ---> ").lower()

    if choice == "yes":
        print("Playing your favorite song...")
        continue

    else:
        print("Closing Music Player...")
        break
