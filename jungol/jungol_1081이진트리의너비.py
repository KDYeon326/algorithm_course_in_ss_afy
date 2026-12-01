import sys

sys.setrecursionlimit(2000)
input = sys.stdin.readline


def record_inorder(node_number, level, children_map, visited_nodes):
    if node_number == -1:
        return

    left_child, right_child = children_map[node_number]

    # 왼쪽 부트리부터 먼저 순회해 왼쪽 열 번호를 먼저 기록
    record_inorder(left_child, level + 1, children_map, visited_nodes)
    # 왼쪽 부트리 순회이 끝나면 현재 노드를 기록해 본인 열 순서를 확정
    visited_nodes.append((node_number, level))
    # 현재 노드 뒤에 오른쪽 부트리를 순회해 더 큰 열 번호로 기록
    record_inorder(right_child, level + 1, children_map, visited_nodes)


def find_widest_level(total_nodes, visited_nodes):
    min_column = [total_nodes + 1] * (total_nodes + 1)
    max_column = [0] * (total_nodes + 1)

    # 중위 순회로 쌓인 순서가 1부터 시작하는 열 번호가 되므로 레벨별 최소, 최대 열 갱신
    for column_index in range(len(visited_nodes)):
        node_number, level = visited_nodes[column_index]
        column_number = column_index + 1

        if column_number < min_column[level]:
            min_column[level] = column_number
        if column_number > max_column[level]:
            max_column[level] = column_number

    best_level = 1
    max_width = 0

    # 각 레벨의 가장 오른쪽 열과 가장 왼쪽 열 사이 간격으로 너비를 구하고 최대 너비 갱신
    for level in range(1, total_nodes + 1):
        if min_column[level] <= max_column[level]:
            width = max_column[level] - min_column[level] + 1
            if width > max_width:
                max_width = width
                best_level = level

    return best_level, max_width


total_nodes = int(input())
children_map = {}

for _ in range(total_nodes):
    node_number, left_child, right_child = map(int, input().split())
    children_map[node_number] = (left_child, right_child)

visited_nodes = []
record_inorder(1, 1, children_map, visited_nodes)

answer_level, answer_width = find_widest_level(total_nodes, visited_nodes)
print(answer_level, answer_width)