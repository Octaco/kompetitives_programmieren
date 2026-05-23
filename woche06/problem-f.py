import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    pos = list(map(int, data[1 : 1 + n]))
    cost = list(map(int, data[1 + n : 1 + 2 * n]))

    if n == 1:
        print(cost[0])
        return

    pos_prefix = [0] * (n + 1)
    running = 0
    for i in range(n):
        running += pos[i]
        pos_prefix[i + 1] = running
    pos_total = pos_prefix[n]

    dp = [cost[i] + i * pos[i] - pos_prefix[i] for i in range(n)]

    for left_tower in range(n - 1):
        pos_left = pos[left_tower]
        dp_left = dp[left_tower]
        split = left_tower
        left_group_cost = 0
        right_group_pos_sum = 0
        right_group_count = 0

        for right_tower in range(left_tower + 1, n):
            pos_right = pos[right_tower]
            midpoint_thr = pos_left + pos_right
            while split + 1 < right_tower and (pos[split + 1] << 1) <= midpoint_thr:
                split += 1
                pos_split = pos[split]
                left_group_cost += pos_split - pos_left
                right_group_count -= 1
                right_group_pos_sum -= pos_split

            right_group_cost = pos_right * right_group_count - right_group_pos_sum
            candidate = dp_left + cost[right_tower] + left_group_cost + right_group_cost

            if candidate < dp[right_tower]:
                dp[right_tower] = candidate

            right_group_count += 1
            right_group_pos_sum += pos_right

    best = 1 << 62

    for i in range(n):
        tail = (pos_total - pos_prefix[i + 1]) - pos[i] * (n - 1 - i)
        total = dp[i] + tail

        if total < best:
            best = total
    print(best)


if __name__ == "__main__":
    main()
