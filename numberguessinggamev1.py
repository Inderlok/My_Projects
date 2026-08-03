import random

print("Think a number between 1 to 50")
print("Computer got 5 questions!!!")
x = ""
choice = input("Is it between 1 to 25? (Y/N/)")
while choice.lower() not in ("y", "n"):
    choice = input("Please enter Y or N:")

if choice.lower() != "n":
    choice = input("Is it between 1-12?(Y/N):")
    if choice.lower() != "n":
        A = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12}

        x = str(random.choice(list(A)))
        choice = input(f"Is the number {x}?(Y/N)")
        if choice.lower() != "y":
            choice = input("Is it between 1-6?(Y/N)")

            if choice.lower() != "n":
                Z = {1, 2, 3, 4, 5, 6}

                x = str(random.choice(list(Z)))
                choice = input(f"Is the number {x}?(Y/N)")
                if choice.lower() != "y":
                    Y = {1, 2, 3}

                    x = str(random.choice(list(Y)))
                    choice = input(f"Is the number {x}?(Y/N)")
                    if choice.lower() != "n":
                        print("IT WAS EASY ")
                    elif choice.lower() != "y":
                        print("BE IN RANGE,YOU ARE OUT OF THE NUMBER RANGE")
                elif choice.lower() != "n":
                    I = {4, 5, 6}

                    x = str(random.choice(list(I)))
                    choice = input(f"Is the number {x}?(Y/N)")
                    if choice.lower() != "n":
                        print("IT WAS EASY ")
                    elif choice.lower() != "y":
                        print("BE IN RANGE,YOU ARE OUT OF THE NUMBER RANGE")

            elif choice.lower() != "n":
                M = {7, 8, 9, 10, 11, 12}

                x = str(random.choice(list(M)))
                choice = input(f"Is the number {x}?(Y/N)")
                if choice.lower() != "n":
                    J = {7, 8, 9}

                    x = str(random.choice(list(J)))
                    choice = input(f"Is the number {x}?(Y/N)")
                    if choice.lower() != "n":
                        print("IT WAS EASY ")
                    elif choice.lower() != "y":
                        print("BE IN RANGE,YOU ARE OUT OF THE NUMBER RANGE")
                    elif choice.lower() != "y":
                        N = {10, 11, 12}

                        x = str(random.choice(list(N)))
                        choice = input(f"Is the number {x}?(Y/N)")
                        if choice.lower() != "n":
                            print("Computer Won")
                        elif choice.lower() != "y":
                            print("BE IN RANGE,YOU ARE OUT OF THE NUMBER RANGE")

    elif choice.lower() != "y":
        B = {13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25}

        x = str(random.choice(list(B)))
        choice = input(f"Is the number {x}?(Y/N)")

        if choice.lower() != "n":
            X = {13, 14, 15, 16, 17, 18}

            x = str(random.choice(list(X)))
            choice = input(f"Is the number {x}?(Y/N)")

            if choice.lower() != "n":
                W = {13, 14, 15}
                x = str(random.choice(list(W)))
                choice = input(f"Is the number {x}?(Y/N)")
                if choice.lower() != "n":
                    print("BE IN RANGE,YOU ARE OUT OF THE NUMBER RANGE")
            elif choice.lower() != "y":
                E = {16, 17, 18}

                x = str(random.choice(list(E)))
                choice = input(f"Is the number {x}?(Y/N)")
                if choice.lower() != "n":
                    print("Computer Won")
                elif choice.lower() != "y":
                    print("Computer lose")
        elif choice.lower() != "y":
            G = {19, 20, 21, 22, 23, 24, 25}

            x = str(random.choice(list(G)))
            choice = input(f"Is the number {x}?(Y/N)")

            if choice.lower() != "n":
                P = {19, 20, 21, 22}
                x = str(random.choice(list(P)))
                choice = input(f"Is the number {x}?(Y/N)")
                if choice.lower() != "y":
                    print("BE IN RANGE,YOU ARE OUT OF THE NUMBER RANGE")
                elif choice.lower() != "n":
                    H = {23, 24, 25}

                    x = str(random.choice(list(H)))
                    choice = input(f"Is the number {x}?(Y/N)")
                    if choice.lower() != "n":
                        print("Computer Won")
                    elif choice.lower() != "y":
                        print("Computer lose")

elif choice.lower() != "y":
        print("So it is between 25 to 50 ")
        choice = input("Is is between 26-38?(Y/N):")
        if choice.lower() != "n":
            C = {26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38}

            x = str(random.choice(list(C)))
            choice = input(f"Is the number {x}?(Y/N)")

            if choice.lower() != "y":
                V = {26, 27, 28, 29, 30, 31, 32}

                x = str(random.choice(list(V)))
                choice = input(f"Is the number {x}?(Y/N)")
                if choice.lower() != "y":
                    U = {26, 27, 28}

                    x = str(random.choice(list(U)))
                    choice = input(f"Is the number {x}?(Y/N)")
                    if choice.lower() != "y":
                        print("Computer lose")
                    elif choice.lower() != "n":
                        print("Computer Won")
                elif choice.lower() != "n":
                    F = {29, 30, 31, 32}

                    x = str(random.choice(list(F)))
                    choice = input(f"Is the number {x}?(Y/N)")
                    if choice.lower() != "n":
                        print("Computer Won")
                    elif choice.lower() != "y":
                        print("Computer lose")

        elif choice.lower() != "y":
         D = {39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50}

        x = str(random.choice(list(D)))
        choice = input(f"Is the number {x}?(Y/N)")
        if choice.lower() != "y":
            T = {39, 40, 41, 42, 43, 44, 45, 46}

            x = str(random.choice(list(T)))
            choice = input(f"Is the number {x}?(Y/N)")
            if choice.lower() != "y":
                S = {39, 40, 41, 42}

                x = str(random.choice(list(S)))
                choice = input(f"Is the number {x}?(Y/N)")
                if choice.lower() != "y":
                    print("Computer Won")
                elif choice.lower() != "n":
                    print("Computer lose")
            elif choice.lower() != "n":
                R = {43, 44, 45, 46}

                x = str(random.choice(list(R)))
                choice = input(f"Is the number {x}?(Y/N)")
                if choice.lower() != "y":
                    print("Computer lose")
                elif choice.lower() != "n":
                    print("Computer Won")
        elif choice.lower() != "n":
            K = {47, 48, 49, 50}

            x = str(random.choice(list(K)))
            choice = input(f"Is the number {x}?(Y/N)")
            if choice.lower() != "y":
                print("Computer Won")
            elif choice.lower() != "n":
                print("Computer lose")