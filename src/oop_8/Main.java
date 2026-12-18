package oop_8;

import java.awt.BorderLayout;
import java.awt.FlowLayout;
import java.awt.GridLayout;
import javax.swing.BorderFactory;
import javax.swing.JComboBox;
import javax.swing.JFrame;
import javax.swing.JLabel;
import javax.swing.JPanel;
import javax.swing.JScrollPane;
import javax.swing.SwingUtilities;

public class Main {
    public static void main(String[] args) {
        SwingUtilities.invokeLater(Main::createWindow);
    }

    private static void createWindow() {
        JFrame frame = new JFrame("Работа 8. Матрицы и паттерны");
        frame.setDefaultCloseOperation(JFrame.DISPOSE_ON_CLOSE);
        frame.setContentPane(createPanel());
        frame.pack();
        frame.setLocationRelativeTo(null);
        frame.setVisible(true);
    }

    static JPanel createPanel() {
        IGenerator[] generators = Generators.available();
        Matrix matrix = new Matrix(10, generators[1]);
        JComboBox<String> choices = new JComboBox<>();
        for (IGenerator generator : generators) {
            choices.addItem(generator.getName());
        }
        choices.setSelectedIndex(1);
        choices.addActionListener(event -> {
            matrix.setGenerator(generators[choices.getSelectedIndex()]);
            matrix.update();
        });

        MatrixListeners.DisplayMatrixListener display = new MatrixListeners.DisplayMatrixListener();
        matrix.addListener(display);
        JPanel stats = new JPanel(new GridLayout(0, 1, 0, 6));
        addStatistic(stats, matrix, "Максимум", new MatrixListeners.CalculateMaxListener());
        addStatistic(stats, matrix, "Сумма", new MatrixListeners.CalculateSumListener());
        addStatistic(stats, matrix, "След", new MatrixListeners.CalculateTraceListener());
        addStatistic(stats, matrix, "Среднее", new MatrixListeners.CalculateMeanListener());

        JPanel controls = new JPanel(new FlowLayout(FlowLayout.LEFT, 8, 4));
        controls.add(new JLabel("Заполнение"));
        controls.add(choices);
        JPanel content = new JPanel(new BorderLayout(10, 8));
        content.setBorder(BorderFactory.createEmptyBorder(10, 12, 12, 12));
        content.add(controls, BorderLayout.NORTH);
        content.add(new JScrollPane(display), BorderLayout.CENTER);
        content.add(stats, BorderLayout.EAST);

        matrix.update();
        return content;
    }

    private static void addStatistic(JPanel panel, Matrix matrix, String label,
            AbstractTextMatrixListener listener) {
        JPanel item = new JPanel(new BorderLayout());
        item.setBorder(BorderFactory.createTitledBorder(label));
        item.add(listener, BorderLayout.CENTER);
        panel.add(item);
        matrix.addListener(listener);
    }
}
