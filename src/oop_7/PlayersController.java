package oop_7;

import javax.swing.JFrame;
import javax.swing.JOptionPane;

class PlayersController {
    private final PlayersModel model;
    private final JFrame frame;

    PlayersController(PlayersModel model, PlayersChooserPanel view, JFrame frame) {
        this.model = model;
        this.frame = frame;
        view.addSelected.addActionListener(event ->
                model.move(true, view.availableList.getSelectedValuesList()));
        view.returnSelected.addActionListener(event ->
                model.move(false, view.teamList.getSelectedValuesList()));
        view.addAll.addActionListener(event -> model.moveAll(true));
        view.returnAll.addActionListener(event -> model.moveAll(false));
        view.save.addActionListener(event -> JOptionPane.showMessageDialog(frame, teamMessage(),
                "Выбранные игроки", JOptionPane.INFORMATION_MESSAGE));
        view.reset.addActionListener(event -> model.reset());
        view.exit.addActionListener(event -> confirmExit());
    }

    private String teamMessage() {
        String[] team = model.selectedPlayers();
        return team.length == 0 ? "Команда пока пуста" : String.join("\n", team);
    }

    void confirmExit() {
        int answer = JOptionPane.showConfirmDialog(frame, "Закрыть окно выбора игроков?",
                "Выход", JOptionPane.OK_CANCEL_OPTION);
        if (answer == JOptionPane.OK_OPTION) {
            frame.dispose();
        }
    }
}
