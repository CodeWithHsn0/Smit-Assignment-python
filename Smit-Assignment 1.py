"""movie_rating = [8.0, 7.5, 5.4, 9.1, 6.3, 6.5, 2.1, 4.8, 3.3]

i = 0
while i <(len(movie_rating)):
    if movie_rating[i] >= 7.0:
        print(movie_rating[i])
        i += 1"""
        
        
fruits = ['banana', 'apple', 'banana', 'orange', 'kiwi', 'banana', 'Cherry', 'Grapes']

new_list = []

i = 0
while i < len(fruits):
    if fruits[i] not in new_list:
        new_list.append(fruits[i])
    i += 1

print(new_list)