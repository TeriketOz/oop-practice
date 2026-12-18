package oop_3;

class Subtraction implements IOperation {
    @Override
    public String getName() {
        return "Вычитание";
    }

    @Override
    public String getSign() {
        return "-";
    }

    @Override
    public int estimate(int a, int b) {
        return a - b;
    }
}
