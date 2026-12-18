package oop_4;

import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;
import javax.swing.JCheckBox;
import javax.swing.JComponent;

class CheckListener implements ActionListener {
    private final JCheckBox checkBox;
    private final JComponent[] components;

    CheckListener(JCheckBox checkBox, JComponent... components) {
        this.checkBox = checkBox;
        this.components = components;
        updateFields();
    }

    @Override
    public void actionPerformed(ActionEvent event) {
        updateFields();
    }

    private void updateFields() {
        for (JComponent component : components) {
            component.setEnabled(checkBox.isSelected());
        }
    }
}
