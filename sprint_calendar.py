"""시작일을 기준으로 번호가 붙은 스프린트 날짜 범위를 생성. / Generate numbered sprint date ranges from a start date."""

import argparse
import datetime as dt

def sprints(start, length=14, count=6):
    rows = []
    for index in range(count):
        first = start + dt.timedelta(days=index * length)
        last = first + dt.timedelta(days=length - 1)
        rows.append((index + 1, first, last))
    return rows

def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("start", type=dt.date.fromisoformat)
    parser.add_argument("--length", type=int, default=14)
    parser.add_argument("--count", type=int, default=6)
    args = parser.parse_args(argv)
    for number, start, end in sprints(args.start, args.length, args.count):
        print(f"{number}\t{start}\t{end}")

if __name__ == "__main__":
    main()
