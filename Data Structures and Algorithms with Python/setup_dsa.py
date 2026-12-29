import os

# Topic-wise mapping matching Code & Debug playlist (Parts 1-94 + DLL 162-167)
PLAYLIST = {
    "01_Basics_and_Complexity": [
        "001_intro_dsa_python.py",
        "002_time_and_space_complexity.py",
        "003_tle_error_explained.py",
        "004_python_operations_time_complexity.py",
    ],
    "02_Basic_Math": [
        "005_extraction_of_digits.py",
        "006_count_digits.py",
        "007_palindrome_number.py",
        "008_armstrong_number.py",
        "009_print_all_factors.py",
    ],
    "03_Hashing": [
        "010_store_frequency_dictionary.py",
        "011_intro_to_hashing.py",
    ],
    "04_Recursion": [
        "012_intro_to_recursion.py",
        "013_recursion_using_parameters.py",
        "014_functional_recursion.py",
        "015_factorial_of_number.py",
        "016_reverse_array_recursion.py",
        "017_string_palindrome_recursion.py",
        "018_fibonacci_number.py",
    ],
    "05_Sorting": [
        "019_selection_sort.py",
        "020_bubble_sort.py",
        "021_insertion_sort.py",
        "022_merge_sort.py",
        "023_quick_sort.py",
    ],
    "06_Arrays_and_Matrices": [
        "024_largest_element.py",
        "025_second_largest_element.py",
        "026_check_if_sorted.py",
        "027_remove_duplicates_sorted.py",
        "028_right_rotate_by_one.py",
        "029_lc189_rotate_array_by_k.py",
        "030_lc283_move_zeros.py",
        "031_linear_search.py",
        "032_merge_two_sorted_arrays.py",
        "033_lc268_missing_number.py",
        "034_lc485_max_consecutive_ones.py",
        "035_lc001_two_sum.py",
        "036_lc053_maximum_subarray_sum.py",
        "037_lc121_buy_and_sell_stock.py",
        "038_lc2149_rearrange_by_sign.py",
        "039_lc128_longest_consecutive_sequence.py",
        "040_2d_list_matrix_basics.py",
        "041_lc073_set_matrix_zeros.py",
        "042_lc048_rotate_matrix_90.py",
        "043_lc054_spiral_matrix.py",
        "044_lc015_3sum.py",
        "045_lc018_4sum.py",
    ],
    "07_Binary_Search": [
        "046_intro_binary_search.py",
        "047_lower_and_upper_bound.py",
        "048_lc035_search_insert_position.py",
        "049_floor_and_ceil.py",
        "050_first_and_last_occurrence.py",
        "051_count_occurrences_sorted.py",
        "052_search_rotated_sorted_array.py",
        "053_search_rotated_sorted_array_ii.py",
        "054_min_in_rotated_sorted_array.py",
    ],
    "08_Linked_Lists": [
        "055_intro_linked_lists.py",
        "056_singly_linked_list_operations.py",
        "057_lc876_middle_of_linked_list.py",
        "058_reverse_linked_list.py",
        "059_lc141_linked_list_cycle.py",
        "060_lc142_linked_list_cycle_ii.py",
        "061_length_of_loop.py",
        "062_lc328_odd_even_linked_list.py",
        "063_lc019_remove_nth_from_end.py",
        "162_intro_doubly_linked_list.py",
        "163_doubly_linked_list_methods.py",
        "164_reverse_doubly_linked_list.py",
        "165_delete_all_occurrences_dll.py",
        "166_find_pairs_sum_dll.py",
        "167_remove_duplicates_sorted_dll.py",
    ],
    "09_Bit_Manipulation": [
        "064_intro_bit_manipulation.py",
        "065_bit_manipulation_basics.py",
        "066_lc2220_min_bit_flips.py",
        "067_lc136_single_number.py",
        "068_lc078_power_set_subsets.py",
    ],
    "10_Advanced_Recursion_and_Backtracking": [
        "069_generate_all_subsequences.py",
        "070_subsequences_with_sum_k.py",
        "071_check_subsequence_sum_k.py",
        "072_count_subsequences_sum_k.py",
        "073_generate_all_binary_strings.py",
        "074_lc022_generate_parentheses.py",
        "075_lc039_combination_sum.py",
        "076_lc040_combination_sum_ii.py",
        "077_subset_sums.py",
        "078_lc216_combination_sum_iii.py",
        "079_lc017_letter_combinations_phone.py",
        "080_lc051_n_queens.py",
        "081_rat_in_a_maze.py",
    ],
    "11_Stacks_and_Queues": [
        "082_implement_stack_arrays.py",
        "083_implement_queue_arrays.py",
        "084_deque_in_python.py",
        "085_stack_using_queue.py",
        "086_queue_using_stack.py",
        "087_stack_queue_using_dll.py",
        "088_lc020_valid_parentheses.py",
        "089_lc155_min_stack.py",
        "090_infix_postfix_prefix.py",
        "091_next_greater_element.py",
        "092_lc503_next_greater_element_ii.py",
        "093_lc735_asteroid_collision.py",
    ],
    "12_Sliding_Window_and_Two_Pointers": [
        "094_lc003_longest_substring_without_repeat.py",
    ],
}

TEMPLATE = '''"""
Topic   : {topic}
Problem : {title}

Approach / Notes:
- 

Time Complexity  : O(?)
Space Complexity : O(?)
"""


def solve():
    pass


if __name__ == "__main__":
    solve()
'''


def main():
    readme_lines = [
        "# Data Structures and Algorithms with Python\n",
        "Playlist tracker matching **Code & Debug** (Parts 1–94 + Doubly Linked List 162–167).\n",
    ]
    created_count = 0

    for folder, files in PLAYLIST.items():
        os.makedirs(folder, exist_ok=True)
        readme_lines.append(f"\n## {folder.replace('_', ' ')}\n")

        for filename in files:
            filepath = os.path.join(folder, filename)
            title = filename.replace(".py", "").replace("_", " ").title()
            readme_lines.append(f"- [ ] `{filename}`\n")

            if not os.path.exists(filepath):
                with open(filepath, "w", encoding="utf-8") as f:
                    f.write(TEMPLATE.format(topic=folder, title=title))
                created_count += 1

    with open("README.md", "w", encoding="utf-8") as f:
        f.writelines(readme_lines)

    print(f"Done! Created {created_count} new files and updated README.md.")


if __name__ == "__main__":
    main()
