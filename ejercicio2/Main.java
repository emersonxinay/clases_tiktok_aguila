import java.util.Scanner;

public class Main {
    public static void main(String[] args) {

        Scanner entrada = new Scanner(System.in);

        System.out.print("Ingrese la nota: ");
        int nota = entrada.nextInt();

        if (nota >= 11) {
            System.out.println("Aprobado");
        } else {
            System.out.println("Desaprobado");
        }
    }
}