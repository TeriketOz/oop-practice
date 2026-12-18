package oop_4;

import java.util.LinkedHashMap;
import java.util.Map;

class CountryInformation {
    private final Map<String, String> information = new LinkedHashMap<>();

    CountryInformation() {
        information.put("Россия", "Информация о России");
        information.put("Германия", "Информация о Германии");
        information.put("Габон", "Информация о Габоне");
        information.put("Япония", "Информация о Японии");
        information.put("Португалия", "Информация о Португалии");
        information.put("Италия", "Информация об Италии");
        information.put("Испания", "Информация об Испании");
        information.put("Сенегал", "Информация о Сенегале");
    }

    String[] getCountries() {
        return information.keySet().toArray(String[]::new);
    }

    String describe(String country) {
        return information.get(country);
    }
}
