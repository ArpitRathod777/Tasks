def min_candies(ratings):
    n = len(ratings)
    candies = [1] * n

    for i in range(1, n):
        if ratings[i] > ratings[i - 1]:
            candies[i] = candies[i - 1] + 1

    for i in range(n - 2, -1, -1):
        if ratings[i] > ratings[i + 1]:
            candies[i] = max(candies[i], candies[i + 1] + 1)

    return sum(candies)


try:
    ratings_input = input("ratings = ")
    ratings = eval(ratings_input.strip())

    if isinstance(ratings, list) and all(isinstance(x, int) for x in ratings):
        print(min_candies(ratings))
    else:
        print("Invalid input! Please enter a list of integers like: [1, 0, 2]")
except:
    print("Invalid input format! Example input: [1, 0, 2]")
