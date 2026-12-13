ratings = [
    (17, 15, 16, 17, 15),
    (16, 18, 19, 17, 19),
    (19, 15, 15, 19, 18),
    (18, 17, 19, 15, 16)
]

# Calculate total points for each competitor (discarding lowest and highest scores)
total_points = list(map(lambda scores: sum(scores) - min(scores) - max(scores), ratings))

print(total_points)
