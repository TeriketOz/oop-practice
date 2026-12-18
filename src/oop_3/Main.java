package oop_3;

public class Main {
    public static void main(String[] args) {
        int a = 120;
        int b = 24;
        IOperation[] operations = {
            new Addition(),
            new Subtraction(),
            new Multiplication(),
            new Maximum()
        };

        for (IOperation operation : operations) {
            System.out.printf("%s%n", operation.getName());
            System.out.printf("%d %s %d = %d%n%n",
                    a, operation.getSign(), b, operation.estimate(a, b));
        }
    }
}
