import sys

input = sys.stdin.readline


def find_shortest_path(station_count, time_table, destination):

    infinite = 10**9
    shortest_time = [infinite] * (station_count + 1)

    # 역추적위해 바로 직전에 지나간 역 번호를 저장
    previous_station = [0] * (station_count + 1)

    # 최단 시간이 확정된 역인지 표시
    visited = [False] * (station_count + 1)

    # 1번 역에서 1번 역까지 걸리는 시간은 0
    shortest_time[1] = 0

    for _ in range(station_count):
        current_station = -1
        minimum_time = infinite

        # 아직 방문하지 않은 역 중에서 현재까지 저장된 최단 시간이 가장 짧은 역
        for station in range(1, station_count + 1):
            if not visited[station] and shortest_time[station] < minimum_time:
                minimum_time = shortest_time[station]
                current_station = station

        # 더 이상 도달 가능한 미방문 역이 없으면 끝
        if current_station == -1:
            break

        # 선택된 역의 최단 시간을 저장
        visited[current_station] = True

        # 현재 역을 거쳐 다른 역으로 갈 때 더 짧은 시간이 나오는지 확인
        for next_station in range(1, station_count + 1):
            move_time = time_table[current_station][next_station]
            candidate_time = shortest_time[current_station] + move_time

            # 기존 기록보다 짧으면 최단 시간과 직전 역 갱신한다.
            if candidate_time < shortest_time[next_station]:
                shortest_time[next_station] = candidate_time
                previous_station[next_station] = current_station

    # 목적지부터 역추적
    path = []
    trace = destination
    while trace != 0:
        path.append(trace)
        trace = previous_station[trace]

    # 1번 역부터 목적지 순서가 되도록 경로를 뒤집는다.
    path.reverse()

    return shortest_time[destination], path


station_count, destination = map(int, input().split())
time_table = [[0] * (station_count + 1)]
for _ in range(station_count):
    row = [0] + list(map(int, input().split()))
    time_table.append(row)

answer_time, answer_path = find_shortest_path(station_count, time_table, destination)
print(answer_time)
print(*answer_path)