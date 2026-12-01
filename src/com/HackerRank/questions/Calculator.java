package com.HackerRank.questions;

abstract class AbstCalculator {
	abstract int add(int a, int b);
}

class Adder extends AbstCalculator {

	@Override
	int add(int a, int b) {
		return a + b;
	}

}

public class Calculator {
	public static void main(String[] args) {
		Adder adder = new Adder(); // because Adder IS-A AbstCalculator , we can also write Adder adder = new Adder();
		System.out.println(adder.add(10, 32)); // 42
		System.out.printf("%-15s%03d","java",65);
		System.out.println();
		String s1="Java";
		int x=65;
		
		String s= String.format("%-15s", s1);
		String t =String.format("%03d", x);
		System.out.println(s+t);
	}
}
