// Objaśnienia cech audio dla osób bez wiedzy o przetwarzaniu dźwięku.
export const GLOSSARY = {
  sampleRate: {
    title: "Częstotliwość próbkowania",
    text:
      "Ile razy na sekundę dźwięk jest „mierzony” przy zamianie na liczby. " +
      "Aplikacja analizuje każdy plik przy 22 050 Hz, dlatego ta wartość jest " +
      "zawsze taka sama, niezależnie od jakości oryginału.",
  },
  tempo: {
    title: "Tempo (BPM)",
    text:
      "Szybkość utworu w uderzeniach na minutę. Około 60–80 BPM to utwory wolne, " +
      "120–130 BPM typowe tempo muzyki tanecznej i popu, a powyżej 160 BPM utwory " +
      "bardzo szybkie. Algorytm czasem myli się o połowę lub dwukrotność " +
      "(np. 70 zamiast 140 BPM).",
  },
  key: {
    title: "Tonacja",
    text:
      "Dźwięk, wokół którego „krąży” melodia, i jej charakter: dur brzmi zwykle " +
      "jaśniej i radośniej, moll smutniej i poważniej. Dopasowanie pokazuje, jak " +
      "bardzo rozkład dźwięków w nagraniu przypomina wzorzec danej tonacji. " +
      "Niska wartość oznacza wynik niepewny, np. gdy utwór zmienia tonację albo " +
      "składa się głównie z perkusji i szumu.",
  },
  loudness: {
    title: "Głośność (RMS)",
    text:
      "Średnia głośność nagrania w decybelach, liczona względem maksymalnego " +
      "poziomu sygnału cyfrowego (0 dB). Wartości są ujemne: im bliżej zera, tym " +
      "nagranie jest głośniejsze (−10 dB to głośniej niż −25 dB).",
  },
  centroid: {
    title: "Centroid spektralny",
    text:
      "Środek ciężkości widma, czyli średnia „wysokość” brzmienia. Wysoka " +
      "wartość oznacza jasne, ostre brzmienie z dużą ilością wysokich tonów " +
      "(np. talerze perkusji), niska – ciemne, basowe.",
  },
  rolloff: {
    title: "Rolloff spektralny",
    text:
      "Częstotliwość, poniżej której mieści się 85% energii dźwięku. Pokazuje, " +
      "jak wysoko sięga brzmienie nagrania. Kompresja stratna (np. MP3 o niskiej " +
      "jakości) może obcinać najwyższe tony, co obniża tę wartość.",
  },
  zcr: {
    title: "Zero-crossing rate",
    text:
      "Jak często przebieg dźwięku przechodzi przez zero (zmienia znak). Jest " +
      "wysoka dla dźwięków szumowych i szeleszczących, takich jak talerze, " +
      "zniekształcona gitara czy spółgłoski syczące, a niska dla czystych, " +
      "niskich tonów.",
  },
  mfcc: {
    title: "Współczynniki MFCC",
    text:
      "Zestaw 13 liczb opisujących barwę dźwięku, czyli to, po czym odróżniamy " +
      "gitarę od fortepianu, nawet gdy grają tę samą nutę. Pojedyncze wartości " +
      "nie mają prostej interpretacji. Służą głównie do porównywania nagrań: " +
      "podobne brzmienie oznacza podobne MFCC.",
  },
};