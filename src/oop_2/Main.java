package oop_2;

import java.awt.BorderLayout;
import java.awt.FlowLayout;
import javax.swing.BorderFactory;
import javax.swing.JButton;
import javax.swing.JComboBox;
import javax.swing.JFrame;
import javax.swing.JLabel;
import javax.swing.JPanel;
import javax.swing.JRootPane;
import javax.swing.JTextField;
import javax.swing.SwingUtilities;

public class Main {
    public static void main(String[] args) {
        SwingUtilities.invokeLater(Main::createWindow);
    }

    private static void createWindow() {
        JFrame frame = new JFrame("Лабораторная 2. Калькулятор");
        frame.setDefaultCloseOperation(JFrame.DISPOSE_ON_CLOSE);
        frame.setContentPane(createPanel(frame.getRootPane()));
        frame.pack();
        frame.setLocationRelativeTo(null);
        frame.setVisible(true);
    }

    static JPanel createPanel(JRootPane rootPane) {
        JPanel panel = new JPanel(new BorderLayout(0, 7));
        panel.setBorder(BorderFactory.createEmptyBorder(12, 12, 12, 12));
        JTextField firstField = new JTextField("12", 8);
        JTextField secondField = new JTextField("3", 8);
        JComboBox<String> operations = new JComboBox<>(new String[]{"+", "-", "*", "/"});
        JButton calculateButton = new JButton("=");
        JTextField resultField = new JTextField(13);
        resultField.setEditable(false);
        JLabel status = new JLabel("Введите два числа и нажмите =");

        JPanel expression = new JPanel(new FlowLayout(FlowLayout.LEFT, 8, 5));
        expression.add(firstField);
        expression.add(operations);
        expression.add(secondField);
        expression.add(calculateButton);
        expression.add(resultField);
        panel.add(expression, BorderLayout.CENTER);
        panel.add(status, BorderLayout.SOUTH);

        calculateButton.addActionListener(event -> {
            try {
                double x = Double.parseDouble(firstField.getText().trim().replace(',', '.'));
                double y = Double.parseDouble(secondField.getText().trim().replace(',', '.'));
                double result = calculate(x, y, (String) operations.getSelectedItem());
                resultField.setText(Double.toString(result));
                status.setText("Результат рассчитан");
            } catch (NumberFormatException e) {
                resultField.setText("");
                status.setText("Введите числа, например 12 или 2,5");
            } catch (ArithmeticException e) {
                resultField.setText("");
                status.setText(e.getMessage());
            }
        });
        rootPane.setDefaultButton(calculateButton);
        return panel;
    }

    static double calculate(double x, double y, String sign) {
        if (!Double.isFinite(x) || !Double.isFinite(y)) {
            throw new NumberFormatException("Требуются конечные числа");
        }
        if ("/".equals(sign) && y == 0) {
            throw new ArithmeticException("На ноль делить нельзя");
        }
        double result;
        switch (sign) {
            case "+":
                result = x + y;
                break;
            case "-":
                result = x - y;
                break;
            case "*":
                result = x * y;
                break;
            case "/":
                result = x / y;
                break;
            default:
                throw new IllegalArgumentException("Неизвестная операция");
        }
        if (!Double.isFinite(result)) {
            throw new ArithmeticException("Результат выходит за допустимые пределы");
        }
        return result;
    }
}
