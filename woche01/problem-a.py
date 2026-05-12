import sys
import math


def calcMaxProfit(prices: list[int], initialMoney: int):
    balance = initialMoney
    stocks = 0

    for today, tomorrow in zip(prices, prices[1:]):
        if tomorrow > today:
            stocks_to_buy = math.floor(balance / today)
            stocks_to_buy = min(stocks_to_buy, 100_000 - stocks)

            stocks += stocks_to_buy
            balance -= stocks_to_buy * today
        elif tomorrow < today:
            balance += stocks * today
            stocks = 0

    # sell remainig stocks
    balance += stocks * prices[-1]
    stocks = 0

    return balance


def main():

    prices = sys.stdin

    prices_int = [int(price) for price in prices]

    print(calcMaxProfit(prices_int[1:], 100))


if __name__ == "__main__":
    main()
