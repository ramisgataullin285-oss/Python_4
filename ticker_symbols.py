import sys


def ticker_sym():
    COMPANIES = {
        'Apple': 'AAPL',
        'Microsoft': 'MSFT',
        'Netflix': 'NFLX',
        'Tesla': 'TSLA',
        'Nokia': 'NOK'
    }
    STOCKS = {
        'AAPL': 287.73,
        'MSFT': 173.79,
        'NFLX': 416.90,
        'TSLA': 724.88,
        'NOK': 3.37
    }

    if len(sys.argv) != 2:
        return

    ticker = sys.argv[1]
    ticker = ticker.upper()

    if ticker in STOCKS:
        for key, value in COMPANIES.items():
            if value == ticker:
                print(key, end=' ')

        price = STOCKS[ticker]
        print(price)
    else:
        print('Unknown ticker')


if __name__ == "__main__":
    ticker_sym()
