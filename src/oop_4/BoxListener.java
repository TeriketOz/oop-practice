package oop_4;

import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;
import javax.swing.JComboBox;
import javax.swing.JLabel;

class BoxListener implements ActionListener {
    private final CountryInformation model;
    private final JComboBox<String> box;
    private final JLabel information;

    BoxListener(CountryInformation model, JComboBox<String> box, JLabel information) {
        this.model = model;
        this.box = box;
        this.information = information;
    }

    @Override
    public void actionPerformed(ActionEvent event) {
        String country = (String) box.getSelectedItem();
        information.setText(model.describe(country));
    }
}
