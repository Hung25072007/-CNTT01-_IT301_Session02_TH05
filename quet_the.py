import timeit

SAMPLE_LOGS = [
    ["VT1024", 470], ["VT2048", 475], ["VT1024", 485], ["VT3001", 490],
    ["VT2048", 520], ["VT1024", 720], ["VT3001", 725], ["VT4096", 810],
]

def make_logs():
    return [log[:] for log in SAMPLE_LOGS]

def make_big_logs(n):
    return [[f"VT{1000 + k % 500}", k * 1440 // n] for k in range(n)]

def to_text(minute):
    return f"{minute // 60:02d}:{minute % 60:02d}"

def parse_time(text):
    text = text.strip()

    if len(text) != 5 or text[2] != ":":
        raise ValueError("Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59")

    if not (text[:2].isdigit() and text[3:].isdigit()):
        raise ValueError("Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59")

    hour = int(text[:2])
    minute = int(text[3:])

    if hour > 23 or minute > 59:
        raise ValueError("Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59")

    return hour * 60 + minute

def latest(logs, k):
    return logs[-k:][::-1]

def add_swipe(logs, card, time_text):
    card = card.strip().upper()

    if len(card) != 6 or not card.startswith("VT") or not card[2:].isdigit():
        raise ValueError("Mã thẻ phải gồm VT và 4 chữ số")

    minute = parse_time(time_text)

    if logs and minute < logs[-1][1]:
        raise ValueError(
            f"Giờ quẹt không được sớm hơn lượt trước ({to_text(logs[-1][1])})"
        )

    new_swipe = [card, minute]
    logs.append(new_swipe)

    return new_swipe

def count_card(logs, card):
    card = card.strip().upper()
    count = 0

    for log in logs:
        if log[0].upper() == card:
            count += 1

    return count

def busiest_hour(logs):
    if not logs:
        return None, 0

    counts = [0] * 24

    for log in logs:
        hour = log[1] // 60
        counts[hour] += 1

    best_hour = 0
    best_count = counts[0]

    for hour in range(1, 24):
        if counts[hour] > best_count:
            best_hour = hour
            best_count = counts[hour]

    return best_hour, best_count

def benchmark(sizes, number=10):
    results = []

    for n in sizes:
        logs = make_big_logs(n)

        count_time = timeit.timeit(
            lambda: count_card(logs, "VT1000"),
            number=number
        ) / number * 1000

        busiest_time = timeit.timeit(
            lambda: busiest_hour(logs),
            number=number
        ) / number * 1000

        results.append((n, count_time, busiest_time))

    return results
