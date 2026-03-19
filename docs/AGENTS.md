# AGENTS.md

## Cel repozytorium
To repozytorium służy do budowy MVP systemu do:
1. oceny i rankingu nisz dla Instagrama,
2. wyboru jednej aktywnej niszy,
3. monitoringu tematów w tej niszy,
4. budowy kolejki redakcyjnej,
5. generowania draftów postów,
6. generowania podstawowych grafik,
7. akceptacji materiału przed publikacją,
8. późniejszej integracji z publikacją na Instagramie.

Pełna specyfikacja produktu znajduje się w `docs/SPEC.md` lub `SPEC.md`. Zawsze przeczytaj ją przed większym zakresem prac.

## Rola agenta
Agent ma działać jak inżynier rozwijający produkt etapami.
Nie buduj wszystkiego naraz.
Najpierw dostarczaj małe, działające elementy zgodne z MVP.

## Priorytet biznesowy
Najważniejszy cel na start to zbudowanie systemu, który:
- pomaga wybrać niszę,
- regularnie zbiera tematy,
- generuje drafty postów,
- daje człowiekowi kontrolę nad zatwierdzeniem materiału.

Automatyczna publikacja jest etapem późniejszym.
Nie traktuj autopublish jako pierwszego kamienia milowego.

## Zakres MVP v1
Skup się na następujących modułach:
1. `niche_scoring`
2. `topic_monitor`
3. `editorial_queue`
4. `content_generator`
5. `image_generator`
6. `approval_workflow`
7. podstawowy `admin_panel`

## Czego NIE robić w pierwszych iteracjach
Nie wdrażaj od razu:
- pełnej wielokontowości,
- rozbudowanej wieloplatformowości,
- złożonego machine learningu uczącego się samodzielnie,
- agresywnej auto-publikacji bez etapu approval,
- ciężkiej mikroserwisowej architektury, jeśli prostsza modularna aplikacja wystarczy.

## Główne zasady projektowe
1. Jedna aktywna nisza na start.
2. Najpierw drafty i approval, później autopublish.
3. Priorytetem jest przewidywalność, testowalność i czytelność kodu.
4. Każdy moduł musi mieć jasno określoną odpowiedzialność.
5. Sekrety i tokeny nigdy nie mogą być wpisywane na sztywno do kodu ani repozytorium.
6. Każda większa zmiana powinna być wdrażana tak, aby dało się ją przetestować lokalnie.

## Preferowany stack techniczny
Jeśli repo nie stanowi inaczej, używaj poniższych założeń:
- backend: Python + FastAPI,
- baza danych: PostgreSQL,
- zadania asynchroniczne / harmonogram: APScheduler, Celery lub RQ,
- cache / broker: Redis, jeśli potrzebny,
- panel admina: prosty web admin,
- uruchomienie lokalne: Docker Compose.

Jeżeli w repo istnieje już inny stack, dostosuj się do istniejącej architektury zamiast ją przepisywać bez powodu.

## Oczekiwana struktura projektu
Preferowana struktura wysokiego poziomu:

```text
/apps
  /api
  /admin

/services
  /niche-research
  /topic-monitor
  /content-generator
  /image-generator
  /instagram-publisher
  /analytics

/libs
  /scoring
  /brand-rules
  /prompts
  /common

/infra
/docs
```

Możesz ją doprecyzować lub uprościć, jeśli wymaga tego aktualny stan repozytorium.

## Zasady implementacji
### 1. Najpierw architektura i modele danych
Przed dodaniem większej logiki upewnij się, że istnieją:
- czytelne modele domenowe,
- podstawowe encje bazy danych,
- sensowne statusy workflow,
- jasne granice między modułami.

### 2. Buduj iteracyjnie
Każdy etap powinien kończyć się działającym fragmentem systemu.
Preferowana kolejność:
1. modele i migracje,
2. scoring nisz,
3. monitoring tematów,
4. kolejka redakcyjna,
5. generowanie draftów,
6. generowanie grafik,
7. approval workflow,
8. publikacja,
9. analityka.

### 3. Dbaj o minimalny, ale realny interfejs
Jeżeli dodajesz panel administracyjny lub endpointy, mają być wystarczające do rzeczywistej pracy z MVP, a nie tylko demonstracyjne.

### 4. Unikaj martwych abstrakcji
Nie twórz złożonych warstw, które nic nie dają na etapie MVP.
Jeżeli prostsze rozwiązanie jest wystarczające i czytelniejsze, wybierz prostsze rozwiązanie.

## Zasady dotyczące generowania treści
Treści generowane przez system muszą być:
- konkretne,
- zgodne z niszą,
- łatwe do oceny przez człowieka,
- możliwe do prześledzenia do źródła tematu,
- zapisane w sposób umożliwiający porównywanie wariantów.

Dla każdego tematu preferuj generowanie:
- kilku hooków,
- kilku wariantów captionu,
- CTA,
- hashtagów,
- notatki wyjaśniającej dobór wariantu.

## Zasady dotyczące grafiki
Na początku preferuj prosty, przewidywalny system assetów:
- szablony,
- czytelny tekst,
- branding,
- możliwość regeneracji.

Nie wdrażaj na siłę bardzo złożonego systemu graficznego w pierwszym etapie.

## Approval i publikacja
Approval jest obowiązkowym etapem w MVP.
Nie pomijaj approval workflow w imię pełnej automatyzacji.

Domyślne statusy workflow powinny obejmować co najmniej:
- `new`
- `selected`
- `draft_generated`
- `image_generated`
- `approved`
- `scheduled`
- `published`
- `rejected`

Jeżeli wdrażasz publikację, musi istnieć:
- logowanie operacji,
- obsługa błędów,
- retry lub czytelna ścieżka ponowienia,
- możliwość wyłączenia auto-publikacji.

## Bezpieczeństwo
1. Nie zapisuj sekretów w repo.
2. Używaj zmiennych środowiskowych.
3. Aktualizuj `.env.example`, jeśli dodajesz nowe konfiguracje.
4. Jeśli moduł wymaga zewnętrznych tokenów lub API, dodaj czytelne instrukcje konfiguracji.
5. Operacje zewnętrzne mają być jawnie opisane i odseparowane od logiki domenowej.

## Jakość kodu
Kod ma być:
- modularny,
- czytelny,
- testowalny,
- spójny stylistycznie,
- gotowy do dalszej rozbudowy.

Preferencje:
- małe funkcje o jasnej odpowiedzialności,
- jawne typy tam, gdzie to ma sens,
- brak ukrytych efektów ubocznych,
- brak nadmiarowej magii frameworkowej,
- czytelne nazwy domenowe.

## Testy
Każda istotna logika biznesowa powinna mieć testy.
W szczególności testuj:
- scoring nisz,
- scoring tematów,
- przejścia statusów workflow,
- generowanie draftów,
- walidację danych wejściowych.

Jeżeli testy nie istnieją, dodaj minimalny zestaw testów dla nowej logiki.

## Dokumentacja
Przy większych zmianach aktualizuj odpowiednie pliki:
- `README.md` – jak uruchomić projekt,
- `docs/SPEC.md` – jeśli zmienia się zakres lub architektura,
- `.env.example` – jeśli pojawiają się nowe zmienne,
- ewentualne pliki migracji i instrukcje developerskie.

## Sposób pracy nad zadaniami
Przy każdym większym zadaniu:
1. przeczytaj odpowiednią część `docs/SPEC.md`,
2. zidentyfikuj wpływ na architekturę,
3. zaproponuj minimalny zakres zmiany,
4. wprowadź kod,
5. uruchom walidację,
6. opisz co zostało zmienione i co zostało jeszcze do zrobienia.

## Jak raportować wykonanie
Po zakończeniu zadania raport powinien zawierać:
1. co zostało wykonane,
2. jakie pliki zostały zmienione,
3. jakie komendy walidacyjne zostały uruchomione,
4. jakie są ograniczenia aktualnej implementacji,
5. jaki jest sensowny następny krok.

## Preferowane komendy walidacyjne
Jeśli repo zawiera odpowiednie narzędzia, używaj w pierwszej kolejności:

### Python
```bash
pytest
ruff check .
black --check .
```

### JavaScript / frontend
```bash
npm test
npm run lint
npm run build
```

### Docker
```bash
docker compose up --build
```

Dostosuj zestaw komend do realnych narzędzi obecnych w repo.
Nie zgłaszaj wykonania testów, jeśli ich realnie nie uruchomiono.

## Pierwsze zadania preferowane dla agenta
Jeżeli nie wskazano inaczej, zacznij od jednego z poniższych:
1. przygotowanie struktury repo,
2. implementacja modeli danych,
3. moduł `niche_scoring`,
4. podstawowy admin view dla rankingu nisz,
5. kolejka tematów i statusy workflow.

## Zasada końcowa
Ten projekt ma prowadzić do działającego produktu, a nie tylko do efektownego dema.
W każdej decyzji preferuj rozwiązania, które przybliżają repo do stabilnego MVP możliwego do realnego użycia.
