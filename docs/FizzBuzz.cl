# An example of a FizzBuzz program made with CustomLang #

def FizzBuzz(max) {
    i = 0;
    while (i <= max) {
        if (i % 15 == 0) {
            print("FizzBuzz");
        }
        elif (i % 3 == 0) {
            print("Fizz");
        }
        elif (i % 5 == 0) {
            print("Buzz");
        }
        else {
            print(i);
        };
        i = i + 1;
    };
};

FizzBuzz(100);