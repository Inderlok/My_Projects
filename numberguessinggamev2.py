high=int(input("Enter thjje higher range : "))
low=int(input("Enter the lower range : "))
attempt=0
print(f"Think a number between {low} and {high}......")
input("PRESS ENTER WHEN READY........")
while low<=high:
    guess=(low+high)//2
    print(f"\n\nIs the number u think of is {guess}")
    attempt+=1
    response=input(f"Is it the number {guess} \nif yes ......press(Y)? \nIf the number is high..........press(H)\nIf the number is low.......... press(L)").upper()
    if response=="Y":
        print(f"I guessed it in {attempt} attempt correctly")
        break
    elif response=="H":
        high=guess-1
    elif response=="L":
        low=guess+1
    else:
        print("INVALID NUMBER")
        attempt-=1
if low > high:
    print("The answers were inconsistent, or the number wasn't in the given range.")
