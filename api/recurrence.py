from datetime import timedelta

def next_date(done_on, frequency_days):
    if frequency_days < 1 or frequency_days > 365:
        raise ValueError("Frequency_days must be between 1 and 365")

    time_to_wait = timedelta(days=frequency_days)
    return done_on + time_to_wait