package com.practice;

import java.util.function.*;

public class Java8Features {

    public static void main(String[] args) {

        // Predicate
        Predicate<Integer> isPositive = number -> number > 0;

        // Function

        Function<String, Integer> getLength = name -> name.length();

        // Consumet -accept()
        Consumer<String> display = name -> System.out.println(name);

        // Supplier
        Supplier<String> message = () -> "Java * revision";
        System.out.println(isPositive.test(20));
        System.out.println(getLength.apply("Vijay"));
        display.accept("Hello");
        System.out.println(message.get());
    }

}
