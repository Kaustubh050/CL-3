import java.rmi.*;
import java.rmi.registry.*;
import java.rmi.server.*;
import java.util.HashMap;

public class HotelServer extends UnicastRemoteObject implements Hotel {

    HashMap<String, Integer> bookings = new HashMap<>();

    HotelServer() throws RemoteException {
        super();
    }

    public String bookRoom(String name, int rooms) {
        bookings.put(name, rooms);
        return rooms + " room(s) booked for " + name;
    }

    public String cancelBooking(String name) {
        if (bookings.containsKey(name)) {
            bookings.remove(name);
            return "Booking cancelled for " + name;
        }
        return "No booking found for " + name;
    }

    public static void main(String[] args) throws Exception {
        LocateRegistry.createRegistry(1099);

        HotelServer obj = new HotelServer();
        Naming.rebind("rmi://localhost/hotel", obj);

        System.out.println("Hotel Server Ready");
    }
}