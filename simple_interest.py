import sys

def simple_interest(p, r, t):
    return (p * r * t) / 100

if __name__ == "__main__":
    try:
        p = float(sys.argv[1])
        r = float(sys.argv[2])
        t = float(sys.argv[3])
    except IndexError:
        p = float(input("Enter principal: "))
        r = float(input("Enter rate: "))
        t = float(input("Enter time: "))
    except ValueError:
        print("Please enter valid numbers.")
        sys.exit(1)

    print("Simple Interest:", simple_interest(p, r, t))
