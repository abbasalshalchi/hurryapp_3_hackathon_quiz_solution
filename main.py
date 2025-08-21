def find_missing_ranges(frames: list[int]) -> dict:
    # handle empty input
    if not frames:
        return {
            "gaps": [],
            "longest_gap": None,
            "missing_count": 0
        }

    # --- sort the frames manually (Bubble Sort)
    n = len(frames)
    for i in range(n):
        for j in range(0, n - i - 1):
            if frames[j] > frames[j + 1]:
                # Swap if elements are in the wrong order
                frames[j], frames[j + 1] = frames[j + 1], frames[j]

    # --- find the missing ranges
    gaps = []               # to store [start, end] of each missing range
    missing_count = 0       # to count all missing frames

    # case A: missing frames at the beginning
    if frames[0] > 1:
        start = 1
        end = frames[0] - 1
        gaps.append([start, end])
        missing_count += (end - start + 1)

    # case B: missing frames between the frames in the list
    for i in range(1, len(frames)):
        if frames[i] > frames[i - 1] + 1:
            start = frames[i - 1] + 1
            end = frames[i] - 1
            gaps.append([start, end])
            missing_count += (end - start + 1)

    # --- find the longest gap
    longest_gap = None
    if gaps:
        longest_gap = gaps[0]
        for gap in gaps:
            current_length = gap[1] - gap[0]
            longest_length = longest_gap[1] - longest_gap[0]
            if current_length > longest_length:
                longest_gap = gap

    return {
        "gaps": gaps,
        "longest_gap": longest_gap,
        "missing_count": missing_count
    }


# Test:
# frames = [1, 2, 3, 5, 6, 10, 11, 16]
# print(find_missing_ranges(frames))
