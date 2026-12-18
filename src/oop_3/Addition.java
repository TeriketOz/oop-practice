package oop_3;

class Addition implements IOperation {
    @Override
    public String getName() {
        return "Сложение";
    }

    @Override
    public String getSign() {
        return "+";
    }

    @Override
    public int estimate(int a, int b) {
        return a + b;
    }
}
