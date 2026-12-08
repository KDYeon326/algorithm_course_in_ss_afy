import sys

input = sys.stdin.readline

COINS = [500, 100, 50, 10, 5, 1]


def calculate_kept_counts(coin_counts, left_price):
    kept_counts = []
    remaining_amount = left_price

    # 큰 금액 동전부터 최대한 남길 수 있는 동전 개수
    for idx in range(len(COINS)):
        coin_value = COINS[idx]
        available_count = coin_counts[idx]
        # 남은 금액을 만들 수 있는 개수와 실제 보유 개수 중 작은 값 선택
        kept_count = min(available_count, remaining_amount // coin_value)
        kept_counts.append(kept_count)
        remaining_amount -= coin_value * kept_count

    return kept_counts


def calculate_used_counts(coin_counts, left_counts):
    used_counts = []

    # 동전별로 전체 개수에서 남기는 개수를 뺌
    for idx in range(len(coin_counts)):
        used_count = coin_counts[idx] - left_counts[idx]
        used_counts.append(used_count)

    return used_counts


target_price = int(input().strip())
coin_counts = list(map(int, input().split()))

# 갖고 있는 동전 총액
total_price = 0
for idx in range(len(COINS)):
    total_price += COINS[idx] * coin_counts[idx]

# 돈 쓰고 남길 금액
left_price = total_price - target_price

left_counts = calculate_kept_counts(coin_counts, left_price)
used_counts = calculate_used_counts(coin_counts, left_counts)

print(sum(used_counts))
print(*used_counts)