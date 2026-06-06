# can you change the seld parameter inside a class
# to something else(say "harry"). Try changing to 
# "stf" or "harry" and see the effect

# ans ==> No problem will occur but its not a good practice

from random import randint

class Train:

    def __init__(slf, trainNo):
         slf.trainNo = trainNo

    def book(slf,  fro, to):
        print(f"Ticket is booked in train no: {slf.trainNo} from {fro} to {to}")

    def getStatus(slf):
         print(f"Train no: {slf.trainNo} is running on time")


    def getFare(slf, fro, to):
         print(f"Ticket dare in train no: {slf.trainNo} from {fro} to {to} is {randint(222,5555 )}")

t  =  Train(12999)
t.book("Rampur" , "Delhi")
t.getStatus()
t.getFare("Rampur" , "Delhi")

