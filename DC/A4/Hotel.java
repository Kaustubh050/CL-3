import java.rmi.*;

public interface Hotel extends Remote {
    String bookRoom(String name, int rooms) throws RemoteException;
    String cancelBooking(String name) throws RemoteException;
}