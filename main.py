def main():
    a,b = map(int,input("Enter the numbers for sum").split())
    ans = sum_two(a,b)
    print(ans)

def sum_two(a:int,b:int):
    return a+b
if __name__=="__main__":
    main()
