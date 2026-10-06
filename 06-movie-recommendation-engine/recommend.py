movies = {'Inception': {'sci-fi', 'thriller'}, 'Interstellar': {'sci-fi', 'drama'}, 'Matrix': {'sci-fi', 'action'}}
target = movies['Inception']
print(sorted(movies, key=lambda m: len(movies[m] & target), reverse=True))
