# SSSF w pigułce: co naprawdę trzeba zrozumieć

Wybór i tłumaczenie najważniejszych idei z README autora SSSF ([README w wersji de31374](https://github.com/disler/super-simple-software-factory/blob/de31374/README.md);
lokalnie: `reference/sssf/README.md`),
ułożone pod jeden cel: zbudować w głowie mapę tego, jak działa fabryka oprogramowania.
Każda sekcja ma trzy części: **idea**, **co już widziałeś** w swoim projekcie, **co to znaczy dla my-factory**.
Zasady fabryki oprogramowania oznaczone `software-factory-principle-N nazwa` są opisane w [software-factory-fundamentals.md](software-factory-fundamentals.md#the-nine-software-factory-principles).
Learning files: [curriculum](curriculum.md) · [fundamentals](software-factory-fundamentals.md) · [lessons and mistakes](lessons-learned.md) · [decisions and journal](decision-log.md) · [setup and recipe](setup-guide.md) · [tips](tips-and-shortcuts.md) · [troubleshooting](troubleshooting.md) · [self-check](self-check-questions.md) · [SSSF README po polsku](README-translated.md)

---

## <a id="readme-1"></a>readme-1 · Jedno zdanie, które wyjaśnia całość

> **Agent proponuje, kod rozstrzyga.** (*Agent proposes, code disposes.*)

- **Idea**: zwykły program w Pythonie (skrypt ADW, *AI Developer Workflow*) decyduje o kolejności kroków,
  o ponowieniach i o tym, czy wynik jest przyjęty. Agent wykonuje pracę tylko wewnątrz jednej, ograniczonej fazy.
- **Co już widziałeś**: w kroku 2 skrypt `adws/adw_prompt.py` wypisał „01 request → 02 prompt”.
  To kod ustalił kroki; agent zrobił tylko krok 02.
- **Dla my-factory**: najpierw piszesz sekwencję kroków jako kod, dopiero potem wpinasz w nią agentów.
  (software-factory-principle-1 deterministic-code-owns-the-workflow-loop)

## <a id="readme-2"></a>readme-2 · Po co to wszystko: problem jednego wielkiego agenta

Gdy oddasz modelowi cały proces wytwarzania oprogramowania naraz, dostajesz maszynę bez szwów:
- nie ma granic między krokami, więc nie wiesz, który krok zawiódł;
- nie ma nazwanego kryterium odbioru, więc „gotowe” znaczy „agent przestał mówić”;
- ponowienie to start od zera, który wyrzuca wszystko, czego agent się nauczył;
- jedyny ślad to zapis rozmowy, który czyta się jak powieść;
- dwa uruchomienia dają dwa różne systemy.

**Rozwiązaniem nie jest lepszy prompt.** Rozwiązaniem jest decyzja: kod odpowiada za kolejność, ponowienia i odbiór,
agent tylko za pracę w jednej fazie. Z tej jednej decyzji wynika cała reszta.

## <a id="readme-3"></a>readme-3 · Trzej aktorzy

- **Inżynier** (człowiek), **kod** i **agenci**. Projekt celowo trzyma ich osobno.
- Sztuka nie polega na uruchamianiu większej liczby agentów, tylko na użyciu każdego z trzech we właściwym momencie.
- **Dla Ciebie**: Twój cel „wyprowadzić człowieka z pętli” oznacza zwężanie pasa inżyniera
  do tego, co tylko człowiek może dać: co budujemy, jak dobre ma być, ile może kosztować.

## <a id="readme-4"></a>readme-4 · Znane polecenia to kod, nie praca agenta

- Uruchomienie testów czy lintera nie wymaga osądu. Agent, który za każdym razem „odkrywa” Twój program testowy,
  zużywa okno kontekstu i pieniądze na coś, co podproces wie od razu.
- Dlatego SSSF **nie ma agenta-testera**: uruchomienie testów to faza typu `code`.
- Gdy kod zawiedzie, porażka wraca do agenta-budowniczego tymi samymi drzwiami, co raport agenta.
- Rachunek płacisz nie przy pierwszym, tylko przy setnym i tysięcznym uruchomieniu.
  (software-factory-principle-2 known-commands-run-as-code-not-as-agent-work)

## <a id="readme-5"></a>readme-5 · Gdzie co mieszka

| Co | Plik lub folder | Jak o tym myśleć |
|---|---|---|
| Lista agentów (roster) | `adws/adw_sssf_config/sssf.config.yaml` | **kim** jest każdy agent: model, prompt, narzędzia, gdzie może pisać |
| Workflowy | `adws/adw_*.py` | **jak** agenci są używani: kolejność faz; krótkie skrypty (40–180 linii) |
| Cała logika niskiego poziomu | `adws/adw_modules/` | silnik: fazy, koperty, bramki, ślad, uprawnienia |
| Twoje prompty | `adws/adw_data/prompt_engineering/{agent}/` | tu żyją Twoje standardy: jak wygląda dobry plan, co musi wyłapać przegląd |
| Rozszerzenia Pi | `adws/adw_data/harness_engineering/` | dodatkowe narzędzia dla wybranych agentów |
| Ślad uruchomień | `adws/adw_data/sessions/`, `sssf.db` | tworzone w trakcie, poza gitem |

- **Najważniejsza reguła**: *skrypty ADW nigdy nie nazywają modelu, nazywają agenta.*
  Zmiana modelu to zmiana jednej linii `model:` w rosterze. (To jest odpowiedź na pytanie z self-check question-6.)

## <a id="readme-6"></a>readme-6 · Roster: kim jest agent i czego mu nie wolno

- Każdy agent ma swój „rdzeń czterech”: kontekst, model, prompt, narzędzia; do tego poziom myślenia (`thinking`)
  i listę miejsc, w których wolno mu pisać (`writes`).
- Planiście dajesz mocny model, budowniczemu tani i szybki. Pytanie brzmi nie „który model jest najlepszy”,
  tylko „który model pasuje do tej jednej fazy”. (software-factory-principle-8 agent-composed-of-model-harness-tools-and-prompt)
- **`tools` to zdolności, `writes` to granica.** `bash` może uruchomić wszystko, `write` sięga każdej ścieżki.
  Dlatego „ten agent niczego nie zmienia” jest egzekwowane **w kodzie**: po każdym wywołaniu repozytorium jest
  porównywane ze stanem sprzed wywołania, nieuprawnione zmiany są cofane, a faza kończy się porażką.
  (software-factory-principle-7 agent-write-boundaries-enforced-by-code-with-rollback)
- **`protected_files`: żaden agent nie może edytować maszynerii, która go ocenia.**
  W Twoim projekcie to samo robią „Protected paths” w `AGENTS.md` mappera: testy i specyfikacje są nietykalne.

## <a id="readme-7"></a>readme-7 · Fazy: trzy rodzaje, jedna konstrukcja

- Każde uruchomienie to ciąg faz. Rodzaje: **engineer** (człowiek), **agent** (prompt na wejściu, typowany wynik na wyjściu,
  sprawdzony przez bramki) i **code** (deterministyczny krok, na przykład commit). Krok kodu nigdy nie jest ukryty w fazie agenta.
- **Sukces trzeba zdobyć.** Każda faza domyślnie jest porażką. Dopiero czyste zakończenie, poprawna koperta
  i zielone bramki zmieniają ją na sukces. (software-factory-principle-3 every-step-fails-until-proven-and-runs-need-separate-acceptance)
- **Drugie pytanie**: `run.finish(accepted=...)`. To, że wszystkie fazy przeszły, nie znaczy jeszcze,
  że uruchomienie jest do przyjęcia. Faza testów, która uruchomiła czerwony zestaw testów, wykonała swoją pracę bezbłędnie.
- **Wzorzec w miniaturze**: budowniczy *proponuje* treść commita w swojej kopercie; *kod* decyduje, czy jej użyć,
  i sam robi commit. Agent nigdy nie wykonuje `git commit`.

## <a id="readme-8"></a>readme-8 · Koperty i bramki

- **Koperta (envelope)**: agent ma dokładnie dwa kanały wyjścia: pliki w `context_handoff/` i końcowy JSON
  sprawdzany według zadeklarowanego typu (pola `status`, `summary`, `artifacts`, `notes_for_next_agent` plus pola roli).
  Kod zapisuje go jako `envelope.json` i wstrzykuje do promptu następnego agenta.
  **Kontekst przechodzi przez kod, nie przez rozmowę.** (software-factory-principle-4 typed-validated-results-handed-between-steps)
- **Co już widziałeś**: koperta z kroku 2 miała `status: success`, zdanie podsumowania i ścieżkę do pliku z ustaleniami.
- **Bramki (gates)** sprawdzają **deklaracje po fakcie**, nie przewidywania: czy zadeklarowane pliki istnieją,
  czy nie są puste, czy JSON się parsuje, czy zmiany zgadzają się z deklaracją, czy testy przechodzą.
  (software-factory-principle-5 agent-claims-verified-by-checks-after-the-fact)
- Gdy coś się nie zgadza, **nic nie startuje od nowa**: ta sama sesja agenta dostaje korektę, która dokładnie nazywa błąd,
  a okno kontekstu zostaje. Korekta kosztuje jedną wiadomość; restart wyrzuca całą wiedzę. (software-factory-principle-6 failures-corrected-inside-the-same-agent-session)
- **Kontrakt wyjścia żyje w trzech miejscach**, które są jedną rzeczą: typ w `data_types.py`, przykład JSON w `user.md`
  agenta (sekcja `## Report`) i `output_type=` w miejscu wywołania. **Zmieniasz jedno, zmieniasz wszystkie trzy.**

## <a id="readme-9"></a>readme-9 · Ślad: wszystko zapisane w trakcie

- Jedna droga danych: **agenci piszą do SQLite, czytelnicy czytają z SQLite**. Zdarzenia trafiają do bazy, gdy agent
  jeszcze pracuje, więc wywołania narzędzi widać w trakcie, a nie na końcu. (software-factory-principle-9 every-run-event-recorded-while-it-happens)
- Pliki (`raw_output.jsonl`, `envelope.json`, `agent_map.json`) to surowy zapis; baza to jego kopia do zapytań.
- **Co już widziałeś**: `just sessions` pokazało identyfikator, status, prośbę, tokeny i koszt każdego uruchomienia.
  Pozostałe polecenia: `just phases <adw_id>`, `just tail <adw_id>`, `just procs <adw_id>`.
- **Dla my-factory**: z tego śladu odpowiadasz na metryki fabryki, na przykład cost-within-budget i steps-recorded.

## <a id="readme-10"></a>readme-10 · Workflowy, które mają znaczenie dla Ciebie

| Workflow | Łańcuch | Kiedy |
|---|---|---|
| `adw_scout` | inżynier → scout | rozpoznanie tylko do odczytu (to uruchomiłeś w kroku 2) |
| `adw_plan` | inżynier → planista | chcesz tylko plan, jeszcze bez budowania |
| `adw_build_test` | budowniczy → testy jako kod → ograniczona pętla poprawek | jest zestaw testów do spełnienia |
| `adw_plan_build_test` | plan → budowa → testy → commit | **standardowy łańcuch** (Twój krok 5; tak zbudowano mappera, [setup-9](setup-guide.md#setup-9-5)) |
| `adw_simple_sdlc` | plan → budowa → testy → przegląd → dokumentacja | praca jest prawdziwa, a jej kształt nieoczywisty |

- `--adw-id` łączy workflowy: drugi workflow z tym samym identyfikatorem wznawia okna kontekstu agentów
  zamiast zaczynać od zera.

## <a id="readme-11"></a>readme-11 · Gdzie to wciąż zawodzi: najważniejsze przed pierwszym prawdziwym uruchomieniem

| Pułapka | Co się dzieje | Co zrobić |
|---|---|---|
| **Faza testów jest zielona na świeżej instalacji** | `adws/adw_modules/quality.py` zawiera polecenia-zaślepki, które zawsze kończą się sukcesem | **Najpierw** wpisz tam prawdziwe polecenia (u Ciebie `uv run pytest -q`, `uv run ruff check .`). Do tego czasu faza testów to teatr |
| Bramki przechodzą, a wynik jest zły | bramka sprawdza tylko to, co da się sprawdzić prostym warunkiem, nie jakość planu ani gust | uruchom agenta-recenzenta albo oceń sam (Twój krok 9 w roadmapie) |
| Agent zawiesza się po cichu | brak zdarzeń, brak tokenów, pusty `raw_output.jsonl` | sprawdź `just procs`, zakończ proces |
| Trzy miejsca kontraktu wyjścia się rozjechały | każde wywołanie spala rundy korekt | popraw typ, przykład i `output_type=` w jednej edycji |
| Model zapisany bez dostawcy | ten sam model jest u kilku dostawców, walidacja odmawia | zawsze `dostawca/model` |

## <a id="readme-12"></a>readme-12 · Czego celowo brakuje

- SSSF działa na **bieżącej gałęzi**. Nie ma gałęzi na każde uruchomienie, piaskownicy wokół agenta, kroku scalania,
  chmury ani fazy akceptacji przez człowieka.
- Autor nazywa to „oczywistymi następnymi rzeczami do zbudowania”, pominiętymi, żeby rdzeń dało się przeczytać za jednym posiedzeniem.
- **Dla Ciebie**: Twoja decyzja o osobnym workspace poza repozytorium projektu ([decision-15](decision-log.md#decision-15))
  to dokładnie ta brakująca część; w praktyce opisuje ją przepis [setup-9](setup-guide.md#setup-9-2).

## <a id="readme-13"></a>readme-13 · Kiedy to się opłaca

- Do jednorazowej funkcji to przesada: daj agentowi prompt i idź dalej.
- Fabryka zarabia na siebie, gdy ten sam workflow chodzi sto razy, gdy walidacja to jedyne, co stoi między Tobą
  a złym scaleniem, i gdy tysięczne uruchomienie ma wyglądać jak pierwsze.

## <a id="readme-14"></a>readme-14 · Od czego zacząć dostosowanie (kolejność, która najszybciej się zwraca)

1. Prawdziwe polecenia testów i jakości w `adws/adw_modules/quality.py`.
2. Prompty w `adws/adw_data/prompt_engineering/{agent}/`: Twoje standardy.
3. Roster: modele, poziomy myślenia, narzędzia, `writes`.
4. Łańcuchy: skopiuj najbliższy workflow i zmień listę faz.
5. Definicja „gotowe” w `adws/adw_modules/gates.py`: jedna bramka to jedna funkcja.
6. Zdolności agentów (rozszerzenia Pi).

Punkty 1–3 to dokładnie dostosowania z [setup-9](setup-guide.md#setup-9-3), które zrobiłeś w kroku 4 roadmapy.

## <a id="readme-15"></a>readme-15 · Czym Twoja instalacja różni się od README

- README każe skopiować przykładowy plik środowiska i wpisać klucz. **U Ciebie niepotrzebne**: Pi trzyma klucz
  w `~/.pi/agent/auth.json`, poza każdym repozytorium.
- README mówi, że klucz dla dostawcy wynika z `~/.pi/agent/models.json`. W praktyce Pi bierze klucz ze zmiennej środowiskowej
  albo z `auth.json`; `models.json` służy do własnych modeli i dostawców. SSSF wymaga jednak, żeby ten plik istniał
  ([problem-1](troubleshooting.md#problem-1)).
- Startowy roster miesza trzech dostawców. Jeden klucz wystarczy, gdy wszyscy agenci dziedziczą model domyślny,
  co w demo zadziałało (Gemini Flash przez OpenRouter).
- **Pułapka, której README nie opisuje**: własna lista `writes` agenta odblokowuje ścieżki z `protected_files`.
  Planista z `writes: [specs/]` mógłby więc edytować Twoje scenariusze. Rozwiązanie: zawęzić go do `specs/plans/`
  i zmienić jego prompty w tej samej edycji ([lesson-15](lessons-learned.md#lesson-15), [decision-20](decision-log.md#decision-20)).

## <a id="readme-16"></a>readme-16 · Dziewięć zasad fabryki oprogramowania na mapie SSSF

| Zasada fabryki oprogramowania | Gdzie w SSSF |
|---|---|
| software-factory-principle-1 deterministic-code-owns-the-workflow-loop | skrypty `adws/adw_*.py` i ich fazy |
| software-factory-principle-2 known-commands-run-as-code-not-as-agent-work | fazy typu `code`, `quality.py`, brak agenta-testera |
| software-factory-principle-3 every-step-fails-until-proven-and-runs-need-separate-acceptance | każda faza domyślnie `fail`; `run.finish(accepted=...)` |
| software-factory-principle-4 typed-validated-results-handed-between-steps | koperty, `data_types.py`, `context_handoff/` |
| software-factory-principle-5 agent-claims-verified-by-checks-after-the-fact | bramki w `gates.py`, sprawdzane po fakcie |
| software-factory-principle-6 failures-corrected-inside-the-same-agent-session | korekty w tej samej sesji Pi (`--session-id`) |
| software-factory-principle-7 agent-write-boundaries-enforced-by-code-with-rollback | `writes`, `protected_files`, porównanie repozytorium przed i po, cofnięcie zmian |
| software-factory-principle-8 agent-composed-of-model-harness-tools-and-prompt | roster: model, prompt, narzędzia, rozszerzenia na agenta |
| software-factory-principle-9 every-run-event-recorded-while-it-happens | `sssf.db` i pliki w `adws/adw_data/sessions/` |

---

> „Vibe coding to nie wiedzieć, jak działa twój system, i nie patrzeć.
> Inżynieria agentowa to wiedzieć, jak działa twój system, tak dobrze, że nie musisz patrzeć.” (IndyDevDan)
