
class color:
   PURPLE = '\033[95m'
   CYAN = '\033[96m'
   DARKCYAN = '\033[36m'
   BLUE = '\033[94m'
   GREEN = '\033[92m'
   YELLOW = '\033[93m'
   RED = '\033[91m'
   BOLD = '\033[1m'
   UNDERLINE = '\033[4m'
   END = '\033[0m'

print(color.BOLD+color.BLUE+"Welcome To Movie Rentals!"+color.END)
print("Hello, user")

class Movie():
    def __init__(self,name,genre):
        self.name=name
        self.genre=genre
        self.available=True

movies=[Movie("Titanic","Romance"),
        Movie("The Flash","Action"),
        Movie("Conjuring","Horror")
        ]
rented_movies=[]

while True:
    print("\n1. View all movies.")
    print("2. View all available movies.")
    print("3. Rent movies.")
    print("4. Return movies.")
    print("5. Check rented movies.")
    print("6. Sort by genre.")
    print("7.Exit")
    choice=int(input("Choose an option:"))

    match choice:
        case 1:
            print("\nAll movies:")
            for idx,mv in enumerate(movies, start=1):
                print(f"{idx}. {mv.name}")

        case 2:
            print("\nAvailable movies:")
            for idx,m in enumerate(movies,start=1):
                print(f"{idx}. {m.name}- {"Available" if m.available else "Unavailable"}")

        case 3:

            try:
                rent=int(input("Enter the movie you want to rent(1-3): "))
            except ValueError:
                print("Enter a number!")
            except Exception:
                print("Something went wrong!")
                continue
            if 1<=rent<=len(movies):
                m=movies[rent-1]
                if m.available:
                    m.available=False
                    print(f"{m.name} has been rented")
                    rented_movies.append(m.name)
                else:
                    print("Not available currently")
            else:
                print("Enter another movie.")

        case 4:
            return_movie=int(input("Enter the corresponding number of the movie you want to return:"))
            if 1<=return_movie<=len(movies):
                m=movies[return_movie-1]
                if not m.available:
                    m.available=True
                    print(f"{m.name} has been returned.")
                else:
                    print("Movie has not been rented!")
            else:
                print("Return a valid movie.")
        case 5:
            print("Rented movies: ")
            for idx,m in enumerate(rented_movies,start=1):
                print(f"{idx}. {m.name}")
        case 6:
            print("\n1. Romance")
            print("2. Horror")
            print("3. Action")
            genre=int(input("Enter the genre of movie(1-3): "))

            if genre==1:
                for romance in movies:
                    if romance.genre=="Romance":
                        print(f"{romance.name}")
                    else:
                        pass
            elif genre==2:
                for horror in movies:
                    if horror.genre=="Horror":
                        print(f".{horror.name}")
                    else:
                        pass
            elif genre==3:
                for action in movies:
                    if action.genre=="Action":
                        print(f"{action.name}")
                    else:
                        pass
            

        case 7:
            print("Thank you for using our rental service!")
            break
        case _:
            print("Invalid")

if __name__=="__main__":
    pass

