package oop_7;

import java.util.List;

class PlayersBase {
    private static final List<String> PLAYERS = List.of(
            "Иванов", "Сычёв", "Месси", "Пеле", "Давыдов", "Соколов",
            "Джордан", "Васильев", "Блохин", "Семёнов", "Коби Брайант");

    static List<String> getPlayers() {
        return PLAYERS;
    }
}
