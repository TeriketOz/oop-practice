package oop_8;

import java.util.ArrayList;
import java.util.List;
import java.util.Objects;

public class Matrix {
    private final int size;
    private final List<IMatrixListener> listeners = new ArrayList<>();
    private int[][] contents;
    private IGenerator generator;

    Matrix(int size, IGenerator generator) {
        if (size <= 0) {
            throw new IllegalArgumentException("Размер матрицы должен быть положительным");
        }
        this.size = size;
        contents = new int[size][size];
        setGenerator(generator);
    }

    void setGenerator(IGenerator generator) {
        this.generator = Objects.requireNonNull(generator);
    }

    public int getSize() {
        return size;
    }

    public int getValue(int row, int column) {
        return contents[row][column];
    }

    void addListener(IMatrixListener listener) {
        listeners.add(Objects.requireNonNull(listener));
    }

    void removeListener(IMatrixListener listener) {
        listeners.remove(listener);
    }

    void update() {
        int[][] next = new int[size][size];
        for (int i = 0; i < size; i++) {
            for (int j = 0; j < size; j++) {
                next[i][j] = generator.getElement(i, j, size);
            }
        }
        contents = next;
        for (IMatrixListener listener : List.copyOf(listeners)) {
            listener.matrixUpdated(this);
        }
    }
}
