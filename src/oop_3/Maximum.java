package oop_3;

class Maximum implements IOperation {
    @Override
    public String getName() {
        return "Максимум";
    }

    @Override
    public String getSign() {
        return "MAX";
    }

    @Override
    public int estimate(int a, int b) {
        return Math.max(a, b);
    }
}
