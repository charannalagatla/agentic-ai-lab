def extract_numbers(text):
    numbers = []
    for word in text.split():
        if word.isdigit():
            numbers.append(int(word))
    return numbers


def compute_average(nums):
    if not nums:
        return 0
    return sum(nums) / len(nums)


def summarize_result(value):
    return f"The computed average is {value:.2f}, which represents the central value."