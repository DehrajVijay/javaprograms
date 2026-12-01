package com.HackerRank.questions;

import java.util.Arrays;
import java.util.Scanner;

public class Comparator {

	// 1. Compare two integers
	public boolean compare(int a, int b) {
		return a == b;
	}

	// 2. Compare two strings
	public boolean compare(String a, String b) {

		if (a == null || b == null) {
			return a == b;
		}

		return a.equals(b);
	}

	// 3. Compare two integer arrays
	public boolean compare(int[] a, int[] b) {
		return Arrays.equals(a, b);
	}

	// Simple driver/test code
	public static void main(String[] args) {
		Comparator comp = new Comparator();

		// Test int comparison
		System.out.println("compare(5, 5): " + comp.compare(5, 5)); // true
		System.out.println("compare(5, 7): " + comp.compare(5, 7)); // false

		// Test String comparison
		System.out.println("compare(\"hello\", \"hello\"): " + comp.compare("hello", "hello")); // true
		System.out.println("compare(\"hello\", \"world\"): " + comp.compare("hello", "world")); // false

		// Test int[] comparison
		int[] arr1 = { 1, 2, 3 };
		int[] arr2 = { 1, 2, 3 };
		int[] arr3 = { 1, 2, 4 };
		int[] arr4 = { 1, 2, 3, 4 };

		System.out.println("compare(arr1, arr2): " + comp.compare(arr1, arr2)); // true
		System.out.println("compare(arr1, arr3): " + comp.compare(arr1, arr3)); // false
		System.out.println("compare(arr1, arr4): " + comp.compare(arr1, arr4)); // false (different length)
	}
}
