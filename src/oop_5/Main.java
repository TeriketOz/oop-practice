package oop_5;

import java.awt.BorderLayout;
import java.awt.FlowLayout;
import javax.swing.BorderFactory;
import javax.swing.JButton;
import javax.swing.JComboBox;
import javax.swing.JFrame;
import javax.swing.JLabel;
import javax.swing.JOptionPane;
import javax.swing.JPanel;
import javax.swing.JRootPane;
import javax.swing.JTextField;
import javax.swing.SwingUtilities;

public class Main {
    public static void main(String[] args) {
        SwingUtilities.invokeLater(Main::createWindow);
    }

    private static void createWindow() {
        JFrame frame = new JFrame("Работа 5. Обработка исключений");
        frame.setContentPane(createPanel(frame.getRootPane()));
        frame.setDefaultCloseOperation(JFrame.DISPOSE_ON_CLOSE);
        frame.pack();
        frame.setLocationRelativeTo(null);
        frame.setVisible(true);
    }

    static JPanel createPanel(JRootPane rootPane) {
        JTextField firstField = new JTextField("10", 8);
        JTextField secondField = new JTextField("2", 8);
        JComboBox<String> signs = new JComboBox<>(new String[]{"+", "-", "*", "/"});
        signs.setSelectedItem("/");
        JButton calculate = new JButton("=");
        JTextField answer = new JTextField(14);
        answer.setEditable(false);

        JPanel fields = new JPanel(new FlowLayout(FlowLayout.LEFT, 8, 5));
        fields.add(firstField);
        fields.add(signs);
        fields.add(secondField);
        fields.add(calculate);
        fields.add(answer);
        JPanel content = new JPanel(new BorderLayout(0, 7));
        content.setBorder(BorderFactory.createEmptyBorder(12, 14, 14, 14));
        content.add(new JLabel("Целочисленный калькулятор"), BorderLayout.NORTH);
        content.add(fields, BorderLayout.CENTER);

        calculate.addActionListener(event -> {
            try {
                long result = calculate(firstField.getText(), secondField.getText(),
                        (String) signs.getSelectedItem());
                answer.setText(Long.toString(result));
            } catch (NumberFormatException e) {
                answer.setText("");
                JOptionPane.showMessageDialog(content, "NumberFormatException\nВведите два целых числа.",
                        "Ошибка ввода", JOptionPane.ERROR_MESSAGE);
            } catch (ArithmeticException e) {
                answer.setText("");
                JOptionPane.showMessageDialog(content, "ArithmeticException\nНа ноль делить нельзя.",
                        "Ошибка вычисления", JOptionPane.ERROR_MESSAGE);
            }
        });
        rootPane.setDefaultButton(calculate);
        return content;
    }

    static long calculate(String first, String second, String sign) {
        long x = Integer.parseInt(first.trim());
        long y = Integer.parseInt(second.trim());
        switch (sign) {
            case "+":
                return x + y;
            case "-":
                return x - y;
            case "*":
                return x * y;
            case "/":
                return x / y;
            default:
                throw new IllegalArgumentException("Неизвестная операция");
        }
    }
}
