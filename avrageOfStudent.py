# get number of subject
numberOfSubject = int(input("neter your number of subject:"))
totalOfScore=0
avrageOfScore=0
# forLoop for get score of subject
for i in range(numberOfSubject):
    scoreOfSubject = float(input("enter your score : ") )
    # sum total of score
    totalOfScore+=scoreOfSubject

print("your total of score is: ",totalOfScore)
print("your avrage is: ",(totalOfScore/numberOfSubject ),"%")


