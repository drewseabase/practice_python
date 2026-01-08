def fizzbuzz():
    num = 0
    while num != 100:
        num+=1
        calc_3 = num % 3
        calc_5 = num % 5

        if calc_3 == 0 and calc_5 == 0:
            print("FizzBuzz")
        elif calc_3 == 0:
            print("Fizz")
        elif calc_5 == 0:
            print("Buzz")
        else:
            print(num)

fizzbuzz()
        