package oop_7;

import java.awt.BorderLayout;
import java.awt.Dimension;
import java.awt.FlowLayout;
import java.awt.GridBagConstraints;
import java.awt.GridBagLayout;
import java.awt.GridLayout;
import java.awt.Insets;
import java.awt.event.KeyEvent;
import javax.swing.BorderFactory;
import javax.swing.JButton;
import javax.swing.JList;
import javax.swing.JMenu;
import javax.swing.JMenuBar;
import javax.swing.JMenuItem;
import javax.swing.JPanel;
import javax.swing.JScrollPane;
import javax.swing.KeyStroke;

class PlayersChooserPanel extends JPanel {
    final JList<String> availableList;
    final JList<String> teamList;
    final JButton addSelected = new JButton(">");
    final JButton addAll = new JButton(">>");
    final JButton returnSelected = new JButton("<");
    final JButton returnAll = new JButton("<<");
    final JButton save = new JButton("Save");
    final JButton reset = new JButton("Reset");
    final JMenuItem exit = new JMenuItem("Exit");

    PlayersChooserPanel(PlayersModel model) {
        super(new BorderLayout(0, 7));
        availableList = new JList<>(model.available);
        teamList = new JList<>(model.team);
        addSelected.setToolTipText("Добавить выделенных игроков");
        addAll.setToolTipText("Добавить всех игроков");
        returnSelected.setToolTipText("Вернуть выделенных игроков");
        returnAll.setToolTipText("Вернуть всех игроков");

        setBorder(BorderFactory.createEmptyBorder(8, 12, 12, 12));
        JPanel toolbar = new JPanel(new FlowLayout(FlowLayout.LEFT, 6, 3));
        toolbar.add(save);
        toolbar.add(reset);
        add(toolbar, BorderLayout.NORTH);
        add(createListsPanel(), BorderLayout.CENTER);
        setPreferredSize(new Dimension(595, 375));
    }

    JMenuBar createMenuBar() {
        JMenu menu = new JMenu("File");
        exit.setAccelerator(KeyStroke.getKeyStroke(KeyEvent.VK_ESCAPE, 0));
        menu.add(exit);
        JMenuBar menuBar = new JMenuBar();
        menuBar.add(menu);
        return menuBar;
    }

    private JPanel createListsPanel() {
        JPanel panel = new JPanel(new GridBagLayout());
        JPanel buttons = new JPanel(new GridLayout(0, 1, 0, 7));
        buttons.add(addSelected);
        buttons.add(addAll);
        buttons.add(returnSelected);
        buttons.add(returnAll);

        GridBagConstraints c = new GridBagConstraints();
        c.weightx = 1;
        c.weighty = 1;
        c.fill = GridBagConstraints.BOTH;
        c.gridx = 0;
        panel.add(listPanel("Доступные игроки", availableList), c);
        c.gridx = 2;
        panel.add(listPanel("Команда", teamList), c);
        c.gridx = 1;
        c.weightx = 0;
        c.fill = GridBagConstraints.NONE;
        c.insets = new Insets(0, 9, 0, 9);
        panel.add(buttons, c);
        return panel;
    }

    private JScrollPane listPanel(String title, JList<String> list) {
        list.setVisibleRowCount(11);
        JScrollPane pane = new JScrollPane(list);
        pane.setBorder(BorderFactory.createTitledBorder(title));
        return pane;
    }
}
