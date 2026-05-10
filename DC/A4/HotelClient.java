import java.rmi.*;
import java.util.Scanner;

public class HotelClient {

    public static void main(String[] args) throws Exception {

        Hotel h = (Hotel) Naming.lookup("rmi://localhost/hotel");

        Scanner sc = new Scanner(System.in);

        System.out.println("1. Book Room");
        System.out.println("2. Cancel Booking");

        System.out.print("Enter choice: ");
        int ch = sc.nextInt();
        sc.nextLine();

        System.out.print("Enter customer name: ");
        String name = sc.nextLine();

        if (ch == 1) {
            System.out.print("Enter number of rooms: ");
            int rooms = sc.nextInt();

            System.out.println(h.bookRoom(name, rooms));

        } else if (ch == 2) {

            System.out.println(h.cancelBooking(name));
        }
    }
}