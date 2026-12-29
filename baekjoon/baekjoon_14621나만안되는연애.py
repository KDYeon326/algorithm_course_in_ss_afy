import sys

input = sys.stdin.readline


def find_parent(parent, node):
    while parent[node] != node:
        parent[node] = parent[parent[node]]
        node = parent[node]
    return node


def union_schools(parent_table, school_a, school_b):
    root_a = find_parent(parent_table, school_a)
    root_b = find_parent(parent_table, school_b)
    if root_a == root_b:
        return False
    if root_a < root_b:
        parent_table[root_b] = root_a
    else:
        parent_table[root_a] = root_b
    return True


school_count, road_count = map(int, input().split())
school_types = [""] + input().split()

# M - W만 이어진 도로만 후보로
candidate_roads = []
for _ in range(road_count):
    school_u, school_v, distance = map(int, input().split())
    if school_types[school_u] != school_types[school_v]:
        candidate_roads.append((distance, school_u, school_v))

candidate_roads.sort()

parent_table = list(range(school_count + 1))
total_distance = 0
connected_roads = 0

for distance, school_u, school_v in candidate_roads:
    if union_schools(parent_table, school_u, school_v):
        total_distance += distance
        connected_roads += 1
        if connected_roads == school_count - 1:
            break

if connected_roads == school_count - 1:
    print(total_distance)
else:
    print(-1)