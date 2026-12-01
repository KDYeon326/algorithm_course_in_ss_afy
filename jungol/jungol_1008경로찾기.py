import sys

def find_minimum_exposure():
    # 시간(1분 단위)을 층으로 두고 최소 일사량 합을 갱신하는 DP BFS
    inf_value = 10 ** 18

    if start_i == end_i and start_j == end_j:
        return 0

    # 모든 이동 비용이 0 이상이므로 단순 경로 최대 길이인 칸 수만큼만 시간을 제한
    # 왔다갔다 하는걸 방지하기 위해서
    total_cells = grid_size * grid_size
    if limit_time < total_cells:
        effective_limit = limit_time
    else:
        effective_limit = total_cells

    start_index = start_i * grid_size + start_j
    end_index = end_i * grid_size + end_j

    # 이전 시각에 이미 더 적은 비용으로 도달한 적이 있으면 이후는 가지치기
    best_cost_now = [inf_value] * total_cells
    best_cost_now[start_index] = 0

    # 현재 시간 시점의 칸별 최소 일사량과 탐색 대상 좌표 list
    current_cost = [inf_value] * total_cells
    current_cost[start_index] = 0
    current_positions = [(start_i, start_j)]

    di = (-1, 1, 0, 0)
    dj = (0, 0, -1, 1)
    minimum_total = inf_value

    for _ in range(effective_limit):
        if not current_positions:
            break

        # 1칸 이동 후의 최소 일사량과 중복 방지용 큐 배열 초기화
        next_cost = [inf_value] * total_cells
        queued_next = [False] * total_cells
        next_positions = []

        for i, j in current_positions:
            cell_index = i * grid_size + j
            base_cost = current_cost[cell_index]

            # 이미 찾은 도착점 최솟값 이상이면 더 진행 X
            if base_cost >= minimum_total:
                continue

            for d in range(4):
                next_i = i + di[d]
                next_j = j + dj[d]

                if next_i < 0 or next_i >= grid_size or next_j < 0 or next_j >= grid_size:
                    continue

                # 건물은 이동 불가, 출발점과 도착점은 일사량 0
                cell_value = grid[next_i][next_j]
                if cell_value == 0:
                    continue

                step_cost = cell_value if cell_value > 0 else 0
                candidate_cost = base_cost + step_cost

                if candidate_cost >= minimum_total:
                    continue

                next_index = next_i * grid_size + next_j

                if candidate_cost >= best_cost_now[next_index]:
                    continue

                # 같은 분 내에 여러 경로로 들어올 때 가장 작은 비용만 남기고 큐에는 한 번만 추가
                if candidate_cost < next_cost[next_index]:
                    best_cost_now[next_index] = candidate_cost
                    next_cost[next_index] = candidate_cost

                    if next_index == end_index:
                        minimum_total = candidate_cost
                    elif not queued_next[next_index]:
                        queued_next[next_index] = True
                        next_positions.append((next_i, next_j))

        current_cost = next_cost
        current_positions = next_positions

    if minimum_total == inf_value:
        return -1
    return minimum_total


input = sys.stdin.readline
first_line = input().split()
grid_size = int(first_line[0])
limit_time = int(first_line[1])
grid = []
for _ in range(grid_size):
    row_values = []
    for data in input().split():
        row_values.append(int(data))
    grid.append(row_values)

start_i = 0
start_j = 0
end_i = 0
end_j = 0

for i in range(grid_size):
    for j in range(grid_size):
        if grid[i][j] == -1:
            start_i = i
            start_j = j
        elif grid[i][j] == -2:
            end_i = i
            end_j = j

result = find_minimum_exposure()
print(result)