numberLargest=int(input("Enter the largest number: "))
numberSmallest=int(input("Enter the smallest number: "))
while(numberSmallest):
    numberStore = numberSmallest
    numberSmallest = numberSmallest % numberLargest
    numberLargest = numberStore
print("HFC is: ", numberLargest)