def FindIntersection(strArr):
    # 1. Remember: strArr should be a list with TWO elements
    #    Each element is a string of numbers separated by commas

    # 2. Get the first string from the list
    #    (this represents the first set of numbers)

    # 3. Get the second string from the list
    #    (this represents the second set of numbers)

    # 4. Split each string by commas so you can work with individual numbers
    #    Be careful about spaces

    # 5. Convert the split values into numbers (or keep them as strings,
    #    but be consistent)

    # 6. Create a place to store numbers that appear in BOTH lists

    # 7. Loop through the numbers in the first list

        # 8. Check if the current number also exists in the second list

            # 9. If it does, add it to your results

    # 10. After checking all numbers:
    #     - If the results list is empty, return "false"
    #     - Otherwise, return the numbers as ONE comma-separated string

    return strArr

print(FindIntersection(input()))