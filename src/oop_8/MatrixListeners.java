package oop_8;

import java.awt.Font;
import java.util.Locale;
import javax.swing.JTextArea;

class MatrixListeners {
    static class DisplayMatrixListener extends JTextArea implements IMatrixListener {
        DisplayMatrixListener() {
            super(11, 42);
            setFont(new Font(Font.MONOSPACED, Font.PLAIN, 15));
            setEditable(false);
        }

        @Override
        public void matrixUpdated(Matrix matrix) {
            StringBuilder output = new StringBuilder();
            for (int i = 0; i < matrix.getSize(); i++) {
                for (int j = 0; j < matrix.getSize(); j++) {
                    output.append(String.format(Locale.ROOT, "%4d", matrix.getValue(i, j)));
                }
                output.append('\n');
            }
            setText(output.toString());
            setCaretPosition(0);
        }
    }

    static class CalculateSumListener extends AbstractTextMatrixListener {
        protected long sum;

        @Override
        protected void initialization(Matrix matrix) {
            sum = 0;
        }

        @Override
        protected void nextStep(Matrix matrix, int row, int column) {
            sum += matrix.getValue(row, column);
        }

        @Override
        protected void finalization(Matrix matrix) {
            setText(Long.toString(sum));
        }
    }

    static class CalculateMaxListener extends AbstractTextMatrixListener {
        private int max;

        @Override
        protected void initialization(Matrix matrix) {
            max = matrix.getValue(0, 0);
        }

        @Override
        protected void nextStep(Matrix matrix, int row, int column) {
            max = Math.max(max, matrix.getValue(row, column));
        }

        @Override
        protected void finalization(Matrix matrix) {
            setText(Integer.toString(max));
        }
    }

    static class CalculateTraceListener extends AbstractTextMatrixListener {
        private long trace;

        @Override
        protected void initialization(Matrix matrix) {
            trace = 0;
        }

        @Override
        protected void nextStep(Matrix matrix, int row, int column) {
            if (row == column) {
                trace += matrix.getValue(row, column);
            }
        }

        @Override
        protected void finalization(Matrix matrix) {
            setText(Long.toString(trace));
        }
    }

    static class CalculateMeanListener extends CalculateSumListener {
        @Override
        protected void finalization(Matrix matrix) {
            double size = matrix.getSize();
            setText(String.format(Locale.ROOT, "%.4f", sum / (size * size)));
        }
    }
}
