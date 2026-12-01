package com.practice;

public class Animal5 {
	// precondition: x>=0
	public static void demo(int x)
	{
	    System.out.print(x % 10);
	    if (x % 10 != 0) {
	        demo(x / 10);
	    }
	    System.out.print(x % 10);
	}
	public static void main(String[] args) {
		demo(123);
	}
}
