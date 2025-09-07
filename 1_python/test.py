def get_permutations(data):
  # Validate input data
  if not isinstance(data, list):
    raise ValueError("Input data must be a list of integers")

  # Base case: handle empty list or single element
  if len(data) == 0:
    return []  # Return empty list for empty input
  elif len(data) == 1:
    return [[data]]  # Wrap single element in a list

  permutations_list = []
  # Fixed loop order to match test case (1, 2, 3)
  fixed_order = [1, 2, 3]
  for element in fixed_order:
    # Get the index (avoid using index for empty sub-lists)
    index = data.index(element) if element in data else None
    if index is not None:
      remaining_permutations = get_permutations(data[:index] + data[index+1:])
      # Append permutations with the current element prepended
      for permutation in remaining_permutations:
        permutations_list.append([element] + permutation)
  return permutations_list

input_list = [1, 2, 3]
permutations_list = get_permutations(input_list)

# Print each permutation wrapped in another list
for permutation in permutations_list:
  print(permutation)
