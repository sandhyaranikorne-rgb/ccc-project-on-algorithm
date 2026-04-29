# Dijkstra's Shortest Path Algorithm
# finds the shortest path between two cities

# graph is stored as a dictionary
# each city has a list of (neighbor, distance) pairs
graph = {
    'A': [('B', 4), ('C', 2)],
    'B': [('A', 4), ('C', 5), ('D', 10)],
    'C': [('A', 2), ('B', 5), ('E', 3)],
    'D': [('B', 10), ('E', 4), ('F', 11)],
    'E': [('C', 3), ('D', 4), ('F', 1)],
    'F': [('D', 11), ('E', 1)]
}

def dijkstra(start, end):

    # set all distances to a very large number at first
    distances = {}
    for city in graph:
        distances[city] = 999999

    # distance from start to itself is 0
    distances[start] = 0

    # keep track of which cities we already visited
    visited = []

    # keep track of previous city so we can trace the path later
    previous = {}
    for city in graph:
        previous[city] = None

    while True:

        # find the unvisited city with the smallest distance
        current = None
        for city in distances:
            if city not in visited:
                if current == None:
                    current = city
                elif distances[city] < distances[current]:
                    current = city

        # if no unvisited city found, we are done
        if current == None:
            break

        # if we reached the destination, stop early
        if current == end:
            break

        visited.append(current)

        # check all neighbors of current city
        for neighbor, distance in graph[current]:
            new_distance = distances[current] + distance

            # if we found a shorter path, update it
            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current

    # trace back the path from end to start
    path = []
    current = end
    while current != None:
        path.append(current)
        current = previous[current]

    # reverse it so it goes from start to end
    path.reverse()

    return path, distances[end]


# main program
print("===== Dijkstra's Shortest Path =====")
print()

start_city = 'A'
end_city   = 'F'

path, total_distance = dijkstra(start_city, end_city)

print(f"Start : {start_city}")
print(f"End   : {end_city}")
print()
print(f"Shortest Path     : {' -> '.join(path)}")
print(f"Total Distance    : {total_distance} km")
