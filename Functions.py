def largest_element(numbers):
    largest = numbers[0]

    for index in range(1, len(numbers)):
        if numbers[index] > largest:
            largest = numbers[index]

    return largest


def reverse_list(numbers):
    reverse = [0] * len(numbers)
    index = 0

    for count in range(len(numbers) - 1, -1, -1):
        reverse[index] = numbers[count]
        index += 1

    return reverse


def occur_element(numbers, element):
    for index in range(len(numbers)):
        if numbers[index] == element:
            return True

    return False


def odd_position(numbers):
    for index in range(1, len(numbers), 2):
        print(numbers[index], end=" ")

    print()


def even_position(numbers):
    even_numbers = []

    for index in range(0, len(numbers), 2):
        even_numbers.append(numbers[index])

    return even_numbers


def running_total(numbers):
    total = []
    sum = 0

    for index in range(len(numbers)):
        sum = sum + numbers[index]
        total.append(sum)

    return total


def palindrome(numbers):
    reverse = reverse_list(numbers)

    for index in range(len(numbers)):
        if numbers[index] != reverse[index]:
            return False

    return True


def sum_for_loop(numbers):
    sum = 0

    for index in range(len(numbers)):
        sum = sum + numbers[index]

    return sum


def sum_while_loop(numbers):
    sum = 0
    index = 0

    while index < len(numbers):
        sum = sum + numbers[index]
        index += 1

    return sum


def sum_do_while_loop(numbers):
    sum = 0
    index = 0

    while True:
        sum = sum + numbers[index]
        index += 1

        if index >= len(numbers):
            break

    return sum


def concatenate_arrays(first_list, second_list):
    result = []

    for count in range(len(first_list)):
        result.append(first_list[count])

    for count in range(len(second_list)):
        result.append(second_list[count])

    return result


def alternate_arrays(first_list, second_list):
    result = []

    for count in range(len(first_list)):
        result.append(first_list[count])
        result.append(second_list[count])

    return result



print("The Largest element is:", largest_element([77, 3, 6, 22, 8]))
print("Reverse List:", reverse_list([16, 20, 5, 8, 4]))
print(occur_element([8, 10, 16, 5, 12], 10))

print("The Element at odd positions are:", end=" ")
odd_position([16, 20, 7, 8, 12, 6, 0])

print("Element on even positions:", even_position([10, 5, 13, 8, 2]))
print(running_total([2, 7, 3, 5]))
print(palindrome([1, 2, 3, 2, 1]))
print("The sum is:", sum_for_loop([5, 9, 12, 3, 20]))
print("The sum is:", sum_while_loop([5, 9, 12, 3, 20]))
print("The sum is:", sum_do_while_loop([5, 9, 12, 3, 20]))
print(concatenate_arrays([5, 10, 15], [3, 6, 9]))
print(alternate_arrays([5, 4, 6], [1, 2, 3]))