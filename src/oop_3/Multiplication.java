package oop_3;

class Multiplication implements IOperation {
    @Override
    public String getName() {
        return "Умножение";
    }

    @Override
    public String getSign() {
        return "*";
    }

    @Override
    public int estimate(int a, int b) {
        return a * b;
    }
}
