from random import randint

class Train:

    def __init__(self, Train_no):
        self.Train_no = Train_no
        
    def book(self, fro, to):
        print(f"Ticket is booked in train no {self.Train_no} from {fro} to {to}")

    def getstatus(self):
        print(f" train no {self.Train_no} is runnig on time")

    def getfare(self, fro, to):
        print(f"Ticket fare in train no {self.Train_no} from {fro} to {to} is {randint(222,5555)}")


t = Train(12399)
t.book("Rampur", "delhi")
t.getstatus()
t.getfare("Rampur", "delhi")