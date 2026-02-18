class speedHigh(Exception):
    def __init__(self):
        super().__init__("Your car crashed!")
class speedLow(Exception):
    def __init__(self):
        super().__init__("Your car stopped!")

class Main():
    def c1(speed):
        if speed>50:
            raise speedHigh()
        elif speed<0:
            raise speedLow()
        else:
            print(f"{speed} is acceptable.")
Main.c1(30)
Main.c1(60)