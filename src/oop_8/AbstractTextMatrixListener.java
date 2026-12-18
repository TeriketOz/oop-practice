package oop_8;

import javax.swing.JTextArea;

abstract class AbstractTextMatrixListener extends JTextArea implements IMatrixListener {
    AbstractTextMatrixListener() {
        super(1, 9);
        setEditable(false);
    }

    @Override
    public final void matrixUpdated(Matrix matrix) {
        initialization(matrix);
        for (int i = 0; i < matrix.getSize(); i++) {
            for (int j = 0; j < matrix.getSize(); j++) {
                nextStep(matrix, i, j);
            }
        }
        finalization(matrix);
    }

    protected abstract void initialization(Matrix matrix);
    protected abstract void nextStep(Matrix matrix, int row, int column);
    protected abstract void finalization(Matrix matrix);
}
