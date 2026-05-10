import java.rmi.*;
import java.util.Scanner;

public class Client {
    public static void main(String[] args) throws Exception {

        Concat obj = (Concat) Naming.lookup("rmi://localhost/concat");

        Scanner sc = new Scanner(System.in);

        System.out.print("Enter first string: ");
        String s1 = sc.nextLine();

        System.out.print("Enter second string: ");
        String s2 = sc.nextLine();

        String result = obj.join(s1, s2);

        System.out.println("Concatenated String: " + result);
    }
}