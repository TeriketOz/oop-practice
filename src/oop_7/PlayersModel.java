package oop_7;

import java.util.Collections;
import java.util.List;
import javax.swing.DefaultListModel;

class PlayersModel {
    final DefaultListModel<String> available = new DefaultListModel<>();
    final DefaultListModel<String> team = new DefaultListModel<>();

    PlayersModel() {
        reset();
    }

    void move(boolean toTeam, List<String> players) {
        DefaultListModel<String> source = toTeam ? available : team;
        DefaultListModel<String> destination = toTeam ? team : available;
        for (String player : players) {
            if (source.removeElement(player)) {
                destination.addElement(player);
            }
        }
    }

    void moveAll(boolean toTeam) {
        DefaultListModel<String> source = toTeam ? available : team;
        move(toTeam, Collections.list(source.elements()));
    }

    String[] selectedPlayers() {
        return Collections.list(team.elements()).toArray(String[]::new);
    }

    void reset() {
        available.clear();
        team.clear();
        available.addAll(PlayersBase.getPlayers());
    }
}
