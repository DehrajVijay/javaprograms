package com.dbaconnection;

import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.util.Scanner;

public class EmployeeInsertData {
	private static final String INSERT_SQL = "INSERT INTO STUDENT (ID, NAME, EMAIL) VALUES (?, ?, ?)";
	private static final String SELECT_SQL = "SELECT * FROM STUDENT";

	public static void main(String[] args) {
		// Scanner is also AutoCloseable in Java 1.8
		try (Scanner sc = new Scanner(System.in)) {

			System.out.println("Press 'i' to Insert or 's' to Select:");
			String entry = sc.next();

			// 1. Open Connection - Auto-closed by try-with-resources
			try (Connection conn = DriverManager.getConnection(DBPropertyLoader.getUrl(), DBPropertyLoader.getUser(),
					DBPropertyLoader.getPassword())) {

				if (entry.equalsIgnoreCase("i")) {
					// 2. Dynamic Insert block
					try (PreparedStatement pstmt = conn.prepareStatement(INSERT_SQL)) {
						System.out.print("Enter ID: ");
						pstmt.setInt(1, sc.nextInt());
						System.out.print("Enter Name: ");
						pstmt.setString(2, sc.next());
						System.out.print("Enter Email: ");
						pstmt.setString(3, sc.next());

						pstmt.executeUpdate();
						System.out.println("Insert successful!");
					} // pstmt auto-closed here

				} else if (entry.equalsIgnoreCase("s")) {
					// 3. Dynamic Select block
					// In Java 1.8, you can declare both pstmt and rs in the header
					try (PreparedStatement pstmt = conn.prepareStatement(SELECT_SQL);
							ResultSet rs = pstmt.executeQuery()) {

						System.out.println("--- Current Student Data ---");
						while (rs.next()) {
							System.out.println("ID: " + rs.getInt("ID") + ", Name: " + rs.getString("NAME")
									+ ", Email: " + rs.getString("EMAIL"));
						}
					} // rs and pstmt auto-closed here
				}

			} catch (SQLException e) {
				System.err.println("Database Error: " + e.getMessage());
			}
			// conn is auto-closed here

		} // sc (Scanner) is auto-closed here
	}
}
