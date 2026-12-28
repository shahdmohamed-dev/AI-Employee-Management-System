def peak_workload(allocations, start_date, end_date):
    events = []
    for allocation in allocations:
        if allocation.start_date > end_date or (allocation.end_date and allocation.end_date < start_date):
            continue
        start = max(allocation.start_date, start_date).toordinal()
        end = min(allocation.end_date or end_date, end_date).toordinal()
        events.extend(((start, allocation.workload_percentage), (end + 1, -allocation.workload_percentage)))

    workload = peak = 0
    for _, change in sorted(events):
        workload += change
        peak = max(peak, workload)
    return peak

