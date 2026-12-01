package com.practice;

import java.util.Arrays;
import java.util.HashMap;
import java.util.Map;

public class Test {
	/**
	 * This method is to search
	 * 
	 * @param x
	 * @param target
	 * @return
	 */
	public static int search(int[] x, int z) {

		for (int i = 0; i < x.length; i++) {
			if (x[i] == z)
				return i;
		}
		return -1;
	}

	public static boolean areDifferent(int[] x, int[] y) {
		for (int i = 0; i < x.length; i++) {
			if (search(y, x[i]) != -1)// for i =0, -1=-1( condition fails.
				return false;

		}

		return true;
	}

	public static boolean areUnique(int[] x) {
		for (int i = 0; i < x.length; i++) {
			for (int j = i + 1; j < x.length; j++) {
				if (x[i] == x[j])
					return false;

			}
		}
		return true;

	}

	// leet code two sum question
	public static int[] twoSum(int[] nums, int target) {
		for (int i = 0; i < nums.length; i++) {
			for (int j = i + 1; j < nums.length; j++) {

				if (nums[i] + nums[j] == target)
					return new int[] { i, j };
				// System.out.println("found");
			}

		}
		return nums;

	}

	// two sum by using HashMap
	public static int[] twoSumByHashMap(int[] nums, int target) {
		Map<Integer, Integer> map = new HashMap<>();
		for (int i = 0; i < nums.length; i++) {
			int diff = target - nums[i];
			if (map.containsKey(diff)) {
				return new int[] { map.get(i), diff };
			}
			map.put(i, nums[i]);// key[number], value[index]
		}
		return nums;

	}

	public static void main(String[] args) {
		int target = 9;
		int[] x = { 1, 2, 3, 4, 5 };
		int[] y = { 6, 7, 8, 9, 10 };
		// System.out.println(areUnique(x));
		// System.out.println(areDifferent(x, y));

		int[] nums = { 2, 7, 11, 15 };
		int[] result = twoSumByHashMap(nums, target);

		// System.out.println(twoSum(nums, target));
		// twoSum(nums, target);
		// System.out.println("The result is: " + Arrays.toString(result));

		String input = "john quincy adams";

		// 1. Split the string by spaces into an array
		String[] words = input.split(" ");
		StringBuilder formattedName = new StringBuilder();

		for (String word : words) {
			// 2. Capitalize the first letter and add the rest of the word
			String capitalized = word.substring(0, 1).toUpperCase() + word.substring(1);

			// 3. Append to the builder with a space
			formattedName.append(capitalized).append(" ");
		}

		// trim() removes the trailing space from the last loop iteration
		System.out.println("Result: " + formattedName.toString().trim());

	}
}