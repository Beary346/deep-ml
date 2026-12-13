def run_etl(csv_text: str) -> list[tuple[str, float]]:
    """Run a simple ETL pipeline over CSV text with header user_id,event_type,value.

    Returns a sorted list of (user_id, total_value) for event_type == "purchase".
    """
    totals = {}

    for line in csv_text.splitlines()[1:]:  # skip the header
        fields = [f.strip() for f in line.split(',')]
        if len(fields) != 3:  # blank or malformed line
            continue

        user_id, event_type, value = fields
        if event_type != 'purchase':
            continue

        try:
            amount = float(value)
        except ValueError:  # bad number, skip the row
            continue

        totals[user_id] = totals.get(user_id, 0.0) + amount

    return sorted(totals.items())