import random
from datetime import datetime, timedelta


def random_datetime(start: datetime, end: datetime):
    """
    Returns a random datetime between start and end.
    """
    delta = end - start
    random_seconds = random.randint(0, int(delta.total_seconds()))
    return start + timedelta(seconds=random_seconds)


def random_past_datetime(days_back: int = 180):
    """
    Returns a random datetime within the past given number of days.
    """
    end = datetime.now()
    start = end - timedelta(days=days_back)
    return random_datetime(start, end)
