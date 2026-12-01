package com.HackerRank.questions;

public class Arithmetic {

    // 1. Sum of Integer array
    public int sum(Integer[] arr) {
        int total = 0;
        if (arr == null) {
            return total;
        }
        for (Integer num : arr) {
            if (num != null) {
                total += num;
            }
        }
        return total;
    }

    // 2. Concatenate String array (no separator)
    public String sum(String[] arr) {
        StringBuilder result = new StringBuilder();
        if (arr == null) {
            return result.toString();
        }
        for (String s : arr) {
            if (s != null) {
                result.append(s);
            }
        }
        return result.toString();
    }

    // Simple driver/test code
    public static void main(String[] args) {
        Arithmetic ar = new Arithmetic();

        // Test Integer[] sum
        Integer[] nums = {1, 2, 3, 4, 5};
        System.out.println("sum(nums): " + ar.sum(nums)); // 15

        // Test String[] concatenation
        String[] words = {"Hello", ", ", "World", "!"};
        System.out.println("sum(words): " + ar.sum(words)); // Hello, World!

        // Edge cases
        Integer[] emptyNums = {};
        System.out.println("sum(emptyNums): " + ar.sum(emptyNums)); // 0

        String[] emptyWords = {};
        System.out.println("sum(emptyWords): \"" + ar.sum(emptyWords) + "\""); // ""
    }
}