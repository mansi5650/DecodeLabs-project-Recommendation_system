movies = {
    "action": ["Avengers", "John Wick", "Mad Max"],
    "comedy": ["3 Idiots", "Dhamaal", "Golmaal"],
    "romance": ["Your Name", "Titanic", "The Notebook"],
    "horror": ["Conjuring", "Insidious", "Annabelle"]
}

interest = input("Enter your favorite genre: ").lower()

if interest in movies:
    print("\nRecommended Movies:")
    for movie in movies[interest]:
        print("-", movie)
else:
    print("Sorry! No recommendations available.")