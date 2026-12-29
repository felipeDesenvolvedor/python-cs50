def main():
    time = convert(input("What time is it? "))

    if 7 <= time <= 8:
        print("breakfast time")
    elif 12 <= time <= 13:
        print("lunch time")
    elif 18 <= time <= 19:
        print("dinner time")

def convert(time):
    hour, minutes = time.strip().split(":")
    return int(hour) + int(minutes) / 60

if __name__ == "__main__":
    main()