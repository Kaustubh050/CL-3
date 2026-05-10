import java.rmi.*;
import java.rmi.registry.*;
import java.rmi.server.*;

public class Server extends UnicastRemoteObject implements Concat {

    Server() throws RemoteException {
        super();
    }

    public String join(String a, String b) {
        return a + b;
    }

    public static void main(String[] args) throws Exception {
        LocateRegistry.createRegistry(1099);

        Server obj = new Server();
        Naming.rebind("rmi://localhost/concat", obj);

        System.out.println("Server Ready");
    }
}