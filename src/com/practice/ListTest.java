package com.practice;

public class ListTest {
	
	public static void main(String[] args) {
		String s1 = "ab";
		String s2 = "a" + "b";
		String s3 = s1.intern();// reference is in string constant pool.
		String s4 = new String("ab");// 1 object created in heap.
		//System.out.println(s2);
		System.out.println(s4 == s3);
		System.out.println(s4.equals(s3));

		
	}

}
