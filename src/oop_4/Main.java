package oop_4;

import java.awt.FlowLayout;
import java.awt.GridLayout;
import java.awt.event.KeyAdapter;
import java.awt.event.KeyEvent;
import javax.swing.BorderFactory;
import javax.swing.BoxLayout;
import javax.swing.ButtonGroup;
import javax.swing.JCheckBox;
import javax.swing.JComboBox;
import javax.swing.JFrame;
import javax.swing.JLabel;
import javax.swing.JPanel;
import javax.swing.JRadioButton;
import javax.swing.JTextField;
import javax.swing.SwingUtilities;

public class Main {
    public static void main(String[] args) {
        SwingUtilities.invokeLater(Main::createWindow);
    }

    private static void createWindow() {
        JFrame frame = new JFrame("Работа 4. События элементов управления");
        frame.setDefaultCloseOperation(JFrame.DISPOSE_ON_CLOSE);
        frame.setContentPane(createPanel());
        frame.pack();
        frame.setLocationRelativeTo(null);
        frame.setVisible(true);
    }

    static JPanel createPanel() {
        JPanel content = new JPanel(new GridLayout(0, 1, 0, 9));
        content.setBorder(BorderFactory.createEmptyBorder(10, 12, 12, 12));
        content.add(createCountryPanel());
        content.add(createPersonalDataPanel());
        content.add(createTextPanel());
        return content;
    }

    private static JPanel createCountryPanel() {
        CountryInformation model = new CountryInformation();
        JComboBox<String> countries = new JComboBox<>(model.getCountries());
        JLabel information = new JLabel(model.describe((String) countries.getSelectedItem()));
        countries.addActionListener(new BoxListener(model, countries, information));
        JPanel panel = new JPanel(new FlowLayout(FlowLayout.LEFT, 9, 10));
        panel.setBorder(BorderFactory.createTitledBorder("Выбор страны"));
        panel.add(countries);
        panel.add(information);
        return panel;
    }

    private static JPanel createPersonalDataPanel() {
        JCheckBox useOwnData = new JCheckBox("Ввести свои данные");
        JTextField name = new JTextField("Анна", 10);
        JTextField surname = new JTextField("Иванова", 10);
        JRadioButton female = new JRadioButton("Женский", true);
        JRadioButton male = new JRadioButton("Мужской");
        ButtonGroup group = new ButtonGroup();
        group.add(female);
        group.add(male);
        useOwnData.addActionListener(new CheckListener(useOwnData, name, surname, female, male));

        JPanel panel = new JPanel();
        panel.setLayout(new BoxLayout(panel, BoxLayout.Y_AXIS));
        panel.setBorder(BorderFactory.createTitledBorder("Личные данные"));
        JPanel fields = new JPanel(new FlowLayout(FlowLayout.LEFT, 7, 3));
        fields.add(new JLabel("Имя"));
        fields.add(name);
        fields.add(new JLabel("Фамилия"));
        fields.add(surname);
        JPanel choice = new JPanel(new FlowLayout(FlowLayout.LEFT, 7, 3));
        choice.add(useOwnData);
        choice.add(female);
        choice.add(male);
        panel.add(choice);
        panel.add(fields);
        return panel;
    }

    private static JPanel createTextPanel() {
        JTextField text = new JTextField(22);
        JLabel size = new JLabel("Длина 0. Короткая строка");
        JLabel greeting = new JLabel("Введите имя или строку");
        text.addKeyListener(new KeyAdapter() {
            @Override
            public void keyReleased(KeyEvent event) {
                String value = text.getText();
                int length = value.length();
                size.setText("Длина " + length + ". " + describeLength(length));
                greeting.setText(value.isEmpty() ? "Введите имя или строку" : "Привет, " + value + "!");
            }
        });
        JPanel panel = new JPanel(new GridLayout(0, 1, 0, 3));
        panel.setBorder(BorderFactory.createTitledBorder("Текстовое поле"));
        panel.add(text);
        panel.add(size);
        panel.add(greeting);
        return panel;
    }

    static String describeLength(int length) {
        if (length <= 5) {
            return "Короткая строка";
        }
        if (length <= 10) {
            return "Нормальная строка";
        }
        return "Длинная строка";
    }
}
