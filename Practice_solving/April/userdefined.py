class Crash(Exception):
    print("Your car crashed")

def speedLimit(speed):
    if speed > 70:
        raise Crash
    else:
        print("Your speed is within the limit")

speedLimit(100)