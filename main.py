s = int(input("Enter the start number: "))
e = int(input("Enter end number: "))

print("The prime numbers between ",s," and ",e," are:")

for num in range(s, e + 1):
    if num > 1:
        for a in range(2, num):
            if num % a == 0:
                break

        else:
            print(num)