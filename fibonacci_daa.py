def fib(n):
    steps = 0
    if n <= 1:
        steps += 1
        return n, steps
    
    a, b = 0, 1
    steps += 2   # for initializing a and b
    
    for i in range(2, n + 1):
        a, b = b, a + b
        steps += 3   # 2 assignments + 1 addition
    
    return b, steps


n = 3
value, step_count = fib(n)
print(f"value: {value} and steps: {step_count}")


#using recursion
def fib(n,steps=0):
 steps+=1
 if n<=1:
     return n,steps
 val1,steps=fib(n-1,steps)
 val2,steps=fib(n-2,steps)
 return val1+val2,steps

n=10
value,step_count=fib(n)
print(f"val={value},steps={step_count}")


def tower_of_hanoi(n, source, auxiliary, destination):
    """
    Recursive function to solve Tower of Hanoi problem.
    """
    if n == 1:
        print(f"Move disk 1 from {source} to {destination}")
        return
    tower_of_hanoi(n - 1, source, destination, auxiliary)
    print(f"Move disk {n} from {source} to {destination}")
    tower_of_hanoi(n - 1, auxiliary, source, destination)


# Take input from the user
n_disks = int(input("Enter the number of disks: "))

# Run the Tower of Hanoi algorithm
print("\nThe sequence of moves are:\n")
tower_of_hanoi(n_disks, 'A', 'B', 'C')

# Print total number of moves
print(f"\nTotal moves required: {2**n_disks - 1}")

    