import sys


def main():

    identity = [[1, 0], [0, 1]]

    lines = [line.strip() for line in sys.stdin if line.strip()]
    code = [list(map(int, line.split())) for line in lines]

    message = []

    while code != identity:
        left = (code[0][0], code[1][0])
        right = (code[0][1], code[1][1])

        if (
            left[0] >= right[0] and left[1] >= right[1]
        ):  # left side is bigger -> last bit must have been a 0
            code[0][0] -= code[0][1]
            code[1][0] -= code[1][1]

            message.append(0)
        elif (
            right[0] >= left[0] and right[1] >= left[1]
        ):  # right side is bigger -> last bit must have been a 1
            code[0][1] -= code[0][0]
            code[1][1] -= code[1][0]

            message.append(1)
        else:
            raise RuntimeError("should not happen")

    print("".join(str(x) for x in reversed(message)))


if __name__ == "__main__":
    main()
