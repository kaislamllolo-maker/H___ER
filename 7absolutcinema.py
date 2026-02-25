class bird:
    def __init__(self):
        print("BATTEL ROYALE READY BIRDS")
    def whoisthis(self):
        print("Bird")
    def swim(self):
        print("SWIMMMMMMMMMMM FASTERRRRRRRRRRRRRRR")
class KerreCrfat(bird):
    def __init__(self):
        super().__init__()
        print("KREEKCRAFT IS READY")
    def whoisthis(self):
        print("KREEKCRAFT")
    def run(self):
        print("RUN FASTER FAT GUY")
peggy = KerreCrfat()
peggy.whoisthis()
peggy.swim()
peggy.run()