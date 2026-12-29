# 1. 최소 물고기 어항에 물고기 추가
def add_fish_to_min_tanks(tanks):
    min_fish = min(tanks)
    for i in range(len(tanks)):
        if tanks[i] == min_fish:
            tanks[i] += 1

# 2, 6. 어항 동그랗게 말아서 배열 변경
def roll_tanks(tanks):
    cols = [[fish] for fish in tanks]
    first_col = cols.pop(0)
    cols[0].extend(first_col)

    while True:
        width = 0
        for col in cols:
            if len(col) >= 2:
                width += 1
            else:
                break

        # 회전 후 바닥 위에 올려놓을 수 있는지 확인 / 높이 > 남은 바닥 열 수면 중단
        height = len(cols[0])
        remain = len(cols) - width
        if height > remain:
            break

        block = cols[:width]
        rest = cols[width:]

        # 블록을 시계방향 90도 회전하여 저장
        rotated = []
        for r in range(height):
            new_col = [block[c][r] for c in range(width - 1, -1, -1)]
            rotated.append(new_col)

        cols = []
        for i in range(height):
            cols.append(rest[i] + rotated[i])
        cols.extend(rest[height:])

    return cols

# 3. 동시에 물고기 배분
def adjust_fish_counts(cols):
    # 각 어항의 물고기 변화량을 저장할 2차원 배열 / 동시에 하려고
    fish_changes = [[0] * len(col) for col in cols]

    # c, r을 순회하며 인접 칸과의 이동량 계산
    for c in range(len(cols)):
        for r in range(len(cols[c])):
            current = cols[c][r]

            # 위, 오른쪽만 진행
            # 위쪽 어항과 비교
            if r + 1 < len(cols[c]):
                up = cols[c][r + 1]
                diff = abs(current - up) // 5
                if diff > 0:
                    if current > up:
                        fish_changes[c][r] -= diff
                        fish_changes[c][r + 1] += diff
                    else:
                        fish_changes[c][r] += diff
                        fish_changes[c][r + 1] -= diff

            # 오른쪽 어항과 비교
            if c + 1 < len(cols) and r < len(cols[c + 1]):
                right = cols[c + 1][r]
                diff = abs(current - right) // 5
                if diff > 0:
                    if current > right:
                        fish_changes[c][r] -= diff
                        fish_changes[c + 1][r] += diff
                    else:
                        fish_changes[c][r] += diff
                        fish_changes[c + 1][r] -= diff

    # 한 번에 변화량 반영
    for c in range(len(cols)):
        for r in range(len(cols[c])):
            cols[c][r] += fish_changes[c][r]

# 4, 7. 평평하게
def flatten_tanks(cols):
    flat = []
    for col in cols:
        flat.extend(col)
    return flat

# 5. 한번더 어항 배열 변경
def stack_second_levitation(tanks):
    n = len(tanks)
    half = n // 2
    cols = []
    for i in range(half):
        cols.append([tanks[half + i], tanks[half - 1 - i]])

    quarter = half // 2
    left = cols[:quarter]
    right = cols[quarter:]

    rotated_left = []
    for col in reversed(left):
        rotated_left.append(list(reversed(col)))

    merged = []
    for i in range(quarter):
        merged.append(right[i] + rotated_left[i])

    return merged


N, K = map(int, input().split())
tanks = list(map(int, input().split()))

count = 0
while max(tanks) - min(tanks) > K:
    add_fish_to_min_tanks(tanks)  # 최소 어항 물고기 채우고

    cols = roll_tanks(tanks)  # 어항 배열 바꾸고
    adjust_fish_counts(cols)  # 물고기 배분하고
    tanks = flatten_tanks(cols)  # 어항 평평하게 만들고

    cols = stack_second_levitation(tanks)  # 반접고 뒤집어서 붙이고 또 반접고 뒤집어서 붙이고
    adjust_fish_counts(cols)  # 물고기 배분하고
    tanks = flatten_tanks(cols)  # 어항 평평하게 하고

    count += 1

print(count)