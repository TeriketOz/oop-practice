package oop_8;

class Generators {
    static IGenerator[] available() {
        return new IGenerator[] {
            new ZeroGenerator(), new IdentityGenerator(), new DiagonalGenerator(),
            new RandomGenerator(), new BorderGenerator(), new CheckerboardGenerator()
        };
    }

    static class ZeroGenerator implements IGenerator {
        @Override
        public String getName() {
            return "Нулевая";
        }

        @Override
        public int getElement(int row, int column, int size) {
            return 0;
        }
    }

    static class IdentityGenerator implements IGenerator {
        @Override
        public String getName() {
            return "Единичная";
        }

        @Override
        public int getElement(int row, int column, int size) {
            return row == column ? 1 : 0;
        }
    }

    static class DiagonalGenerator implements IGenerator {
        @Override
        public String getName() {
            return "Диагональная";
        }

        @Override
        public int getElement(int row, int column, int size) {
            return row == column ? (int) (Math.random() * 100) : 0;
        }
    }

    static class RandomGenerator implements IGenerator {
        @Override
        public String getName() {
            return "Случайная";
        }

        @Override
        public int getElement(int row, int column, int size) {
            return (int) (Math.random() * 100);
        }
    }

    static class BorderGenerator implements IGenerator {
        @Override
        public String getName() {
            return "Случайная кайма";
        }

        @Override
        public int getElement(int row, int column, int size) {
            boolean edge = row == 0 || column == 0 || row == size - 1 || column == size - 1;
            return edge ? (int) (Math.random() * 10) : 0;
        }
    }

    static class CheckerboardGenerator implements IGenerator {
        @Override
        public String getName() {
            return "Шахматная";
        }

        @Override
        public int getElement(int row, int column, int size) {
            return (row + column) % 2 == 0 ? 1 : 0;
        }
    }
}
