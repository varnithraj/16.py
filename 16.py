num1=(input("enter a letter like a b c d e f g h i j k l m n o p q r s t u v w x y z"))
num2=(input("enter another letter like a b c d e f g h i j k l m n o p q r s t u v w x y z"))

if num1 == num2:
    print("both are letters")
    
elif num1 or num2:
    print("one of them are letters")

else:
    print("both are not letters")