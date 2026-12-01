package com.practice;

public class ConstructorOverloading {
	String name;
	int age;
	int id;

	public ConstructorOverloading(String name, int id) {

		this.name = name;
		this.id = id;
	}

	public ConstructorOverloading(String name, int id, int age) {
		this.name = name;
		this.id = id;
		this.age = age;
	}

	public void display() {
		System.out.println(id+"   "+name + "  " + age);

	}

	public static void main(String[] args) {
		ConstructorOverloading co = new ConstructorOverloading("mahadev", 01);
		ConstructorOverloading co1 = new ConstructorOverloading("mahadev", 01, 100);

		co.display();

	}

}
