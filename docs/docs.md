# CustomLang Syntax

## I/O

- Use `input("prompt")` to take input from the user
- Use `print(object)` to print the object to the console

Eg.

```
print(input("Type something: "));
```

Would print back whatever the user typed

## Conditions

- CustomLang supports if, elif and else statements, in this syntax:

```
if (condition) {
    do something
}
elif (condition) {
    do something else
}
else (condition) {
    do something else else
}
```

## Loops

- There are no for loops in CustomLang, however there are while loops:

```
while (condition) {
    do something
};
```

## Functions

### Defining Functions

- To define functions, use the `def` keyword. Eg.

```
def func(a, b) {
    print("Returning " + (a + b))
    return a + b;
};
```

### Calling Functions

- To call a function, use the following syntax:

```
func_name(arg1, arg2, ...)
```

For example, for the previously defined function `func`:

```
func(1, 2); # Prints "Returning 3" #
```

> NOTE: keyword arguments are not supported yet
