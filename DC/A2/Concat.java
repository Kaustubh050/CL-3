import java.rmi.*;

public interface Concat extends Remote {
    String join(String a, String b) throws RemoteException;
}