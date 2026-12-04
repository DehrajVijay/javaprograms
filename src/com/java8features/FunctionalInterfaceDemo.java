package com.java8features;

interface Calculator {

    // Abstract method
    int multiply(int a, int b);

    // Default method
    default void message() {
        System.out.println("Multiplication completed");
    }

    // Static method
    static void info() {
        System.out.println("Calculator Interface");
    }
}

public class FunctionalInterfaceDemo {

    public static void main(String[] args) {

        Calculator c = (a, b) -> a * b;

        System.out.println(c.multiply(5, 4));

        c.message();

        Calculator.info();
    }
}
