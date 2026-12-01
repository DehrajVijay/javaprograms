package com.HackerRank.questions;

import java.io.IOException;
import java.util.Calendar;
import java.util.Locale;
import java.util.Scanner;

// Creating a findDay method 
class Result {
	public static String findDay(int day, int month, int year) {
		Calendar cal = Calendar.getInstance();
		cal.set(year, month - 1, day); // value for month is 0 based. eg: 0 jan, 1 feb

		String dayMonth = cal.getDisplayName(cal.DAY_OF_WEEK, cal.LONG,
				Locale.US).toUpperCase();

		return dayMonth;
	}
}

public class GetDayfromDate_1 {

	public static void main(String[] args) throws IOException {
		System.out.println("Enter the date");
		Scanner sc = new Scanner(System.in);

		int day = sc.nextInt();
		int month = sc.nextInt();
		int year = sc.nextInt();
		String result = Result.findDay(day, month, year);

		System.out.println(result);
		System.out.printf("%02d %02d %02d is %s%n", day, month, year, result);
		sc.close();

	}

}
