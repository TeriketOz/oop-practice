package oop_1;

import java.io.File;
import java.io.IOException;
import java.io.PrintStream;
import java.nio.charset.StandardCharsets;

class Product {
    private static final String FORMAT = "%20s %4d %6b%n";

    final String name;
    final int price;
    final boolean inStock;

    public Product(String name, int price, boolean inStock) {
        this.name = name;
        this.price = price;
        this.inStock = inStock;
    }

    void print() {
        System.out.printf(FORMAT, name, price, inStock);
    }

    void printToFile(PrintStream out) {
        out.printf(FORMAT, name, price, inStock);
    }
}

public class Main {
    public static void main(String[] args) {
        Product[] products = {
            new Product("Маяк", 45, true),
            new Product("Атлас", 120, false),
            new Product("Риф", 20, true),
            new Product("Блокнот", 150, true),
            new Product("Ручка", 45, true),
            new Product("Папка", 120, false),
            new Product("Карандаш", 30, true),
            new Product("Степлер", 350, true),
            new Product("Ластик", 25, false),
            new Product("Маркер", 90, true),
            new Product("Линейка", 45, true),
            new Product("Ножницы", 210, true),
            new Product("Клей-карандаш", 70, false),
            new Product("Тетрадь", 80, true),
            new Product("Пенал", 480, true)
        };
        printProducts("Исходный порядок", products);

        Product[] byPrice = products.clone();
        sortByPrice(byPrice);
        printProducts("По убыванию цены", byPrice);

        Product[] byName = products.clone();
        sortByName(byName);
        printProducts("По названию", byName);

        File file = new File("data.txt");
        try (PrintStream out = new PrintStream(file, StandardCharsets.UTF_8)) {
            for (Product product : byPrice) {
                product.printToFile(out);
            }
            if (out.checkError()) {
                throw new IOException("Не удалось записать все данные");
            }
        } catch (IOException e) {
            System.err.println("Ошибка записи: " + e.getMessage());
            return;
        }
        System.out.println("Сохранено в " + file.getAbsolutePath());
    }

    static void sortByPrice(Product[] products) {
        for (int i = 0; i < products.length - 1; i++) {
            int jMax = i;
            for (int j = i + 1; j < products.length; j++) {
                if (products[jMax].price < products[j].price) {
                    jMax = j;
                }
            }
            Product temp = products[i];
            products[i] = products[jMax];
            products[jMax] = temp;
        }
    }

    static void sortByName(Product[] products) {
        for (int i = 0; i < products.length - 1; i++) {
            int jMin = i;
            for (int j = i + 1; j < products.length; j++) {
                if (products[j].name.compareTo(products[jMin].name) < 0) {
                    jMin = j;
                }
            }
            Product temp = products[i];
            products[i] = products[jMin];
            products[jMin] = temp;
        }
    }

    private static void printProducts(String title, Product[] products) {
        System.out.println(title);
        for (Product product : products) {
            product.print();
        }
        System.out.println();
    }
}
