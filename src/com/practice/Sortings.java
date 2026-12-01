package com.practice;

import java.util.List;
import java.util.Arrays;
import java.util.Comparator;
import java.util.Map;
import java.util.HashMap;
import java.util.TreeMap;

public class Sortings {

    public static void main(String[] args) {

        Map<String, String> map = new TreeMap<>();
        map.put("b", "Banana");
        map.put("a", "Apple");
        map.put("c", "Cherry");

        // Map<String, String> sorted = new TreeMap<>(map);
        System.out.println(map);
    }

}
