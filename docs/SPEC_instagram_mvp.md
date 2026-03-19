# SPECYFIKACJA PRODUKTU MVP
## System do wyboru niszy, monitoringu tematów, generowania postów i publikacji na Instagramie

## 1. Cel projektu

Celem projektu jest stworzenie systemu, który wspiera budowę zyskownego konta na Instagramie poprzez:

1. wybór niszy o potencjale biznesowym,
2. stały monitoring tej niszy,
3. automatyczne generowanie treści i grafik,
4. publikację treści na Instagramie,
5. analizę wyników i doskonalenie systemu.

System ma być budowany etapami.  
Pierwsza wersja nie ma być „magicznym agentem od wszystkiego”, tylko **kontrolowanym produktem**, który można rozwijać, testować i mierzyć.

---

## 2. Założenia biznesowe

### 2.1 Problem biznesowy
Ręczne prowadzenie Instagrama wymaga:
- wyboru opłacalnego kierunku,
- regularnego szukania tematów,
- tworzenia treści,
- przygotowywania grafiki,
- publikacji,
- mierzenia wyników.

To jest czasochłonne, nieskalowalne i trudne do utrzymania regularnie.

### 2.2 Cel biznesowy
System ma zmniejszyć koszt operacyjny tworzenia contentu i zwiększyć regularność publikacji, przy jednoczesnym zachowaniu jakości oraz możliwości monetyzacji.

### 2.3 Oczekiwany efekt końcowy
Finalnie system ma działać jako półautomatyczny lub automatyczny pipeline:

**wybór niszy → monitoring tematów → kolejka tematów → generowanie posta → generowanie grafiki → akceptacja lub auto-publikacja → analiza wyników**

---

## 3. Zakres projektu

### 3.1 Zakres docelowy
System w finalnej wersji ma realizować:

1. wybór niszy o potencjale zyskowym,
2. regularny monitoring wybranej niszy,
3. generowanie gotowego posta,
4. generowanie dopasowanej grafiki,
5. automatyczną publikację na Instagramie,
6. analizę wyników i ulepszanie logiki.

### 3.2 Zakres MVP v1
Pierwsza wersja MVP ma obejmować:

1. moduł oceny i rankingu nisz,
2. wybór jednej aktywnej niszy,
3. moduł monitoringu tematów,
4. kolejkę tematów do opracowania,
5. generator draftów postów,
6. generator podstawowych grafik,
7. panel akceptacji,
8. ręczne lub półautomatyczne publikowanie.

### 3.3 Poza zakresem MVP
W pierwszej wersji nie budujemy:
- rozbudowanego systemu wielokontowego,
- pełnej optymalizacji kampanii reklamowych,
- zaawansowanego machine learningu uczącego się samodzielnie,
- obsługi wielu platform społecznościowych naraz,
- autonomicznego wybierania wielu nisz jednocześnie.

---

## 4. Główne decyzje projektowe

### 4.1 Jedna nisza na start
System ma na początku pracować tylko na **jednej aktywnej niszy**.  
Powód: zbyt wczesna obsługa wielu nisz zwiększa złożoność i utrudnia walidację.

### 4.2 Najpierw drafty, potem auto-publikacja
System najpierw ma generować drafty do akceptacji.  
Automatyczna publikacja ma zostać dodana dopiero po potwierdzeniu jakości.

### 4.3 Kod i logika jako osobny produkt
Codex ma służyć do budowy produktu, ale finalny system ma działać jako normalna aplikacja/backend, a nie jako jednorazowy prompt.

### 4.4 Priorytet: przewidywalność nad „magiczność”
Lepszy jest system prostszy, ale kontrolowalny, niż efektowny agent, który tworzy treści niskiej jakości.

---

## 5. Użytkownicy systemu

### 5.1 Główny użytkownik
Właściciel projektu / operator konta Instagram.

**Potrzeby:**
- szybki wybór kierunku,
- regularne pomysły na treści,
- ograniczenie ręcznej pracy,
- możliwość akceptacji lub odrzucenia materiału,
- publikacja i analiza wyników.

### 5.2 Rola systemu
System nie ma zastępować strategii w 100%, tylko:
- zbierać dane,
- porządkować decyzje,
- generować materiały,
- skracać czas produkcji contentu.

---

## 6. Cele funkcjonalne

System ma umożliwiać:

### 6.1 Wybór niszy
- zdefiniowanie listy kandydatów,
- ocenę nisz według wag,
- ranking nisz,
- wybór jednej aktywnej niszy.

### 6.2 Monitoring
- regularne pobieranie danych ze źródeł,
- deduplikację tematów,
- scoring tematów,
- budowę kolejki redakcyjnej.

### 6.3 Generowanie treści
- tworzenie hooka,
- tworzenie captionu,
- tworzenie CTA,
- tworzenie hashtagów,
- generowanie kilku wariantów.

### 6.4 Generowanie grafiki
- generowanie grafiki na podstawie szablonów lub promptów,
- zapis grafiki w katalogu projektu lub storage,
- powiązanie grafiki z draftem posta.

### 6.5 Akceptacja
- podgląd draftów,
- zatwierdzenie,
- odrzucenie,
- poprawki i regeneracja.

### 6.6 Publikacja
- publikacja ręczna,
- planowanie publikacji,
- docelowo automatyczna publikacja.

### 6.7 Analityka
- zapis wyników publikacji,
- analiza skuteczności tematów,
- analiza skuteczności formatów,
- analiza skuteczności CTA.

---

## 7. Wymagania funkcjonalne

### 7.1 Moduł wyboru niszy

**System musi:**
- przyjmować listę nisz do oceny,
- przechowywać kryteria oceny,
- liczyć wynik końcowy dla każdej niszy,
- zwracać ranking nisz,
- umożliwiać wybór aktywnej niszy.

**Kryteria oceny przykładowe:**
- potencjał monetyzacji,
- częstotliwość nowych tematów,
- konkurencyjność,
- łatwość produkcji contentu,
- możliwość automatyzacji,
- zgodność z doświadczeniem właściciela.

**Wynik:**
- tabela rankingowa,
- score końcowy,
- uzasadnienie.

### 7.2 Moduł monitoringu tematów

**System musi:**
- pobierać dane z określonych źródeł,
- normalizować wpisy,
- usuwać duplikaty,
- przypisywać wynik ważności,
- zapisywać temat do kolejki redakcyjnej.

**Każdy temat powinien mieć:**
- tytuł,
- źródło,
- datę wykrycia,
- krótkie streszczenie,
- score,
- status,
- powiązanie z niszą.

### 7.3 Moduł kolejki redakcyjnej

**System musi:**
- przechowywać tematy do obróbki,
- ustalać priorytety,
- oznaczać status,
- pozwalać na ręczne przestawianie priorytetu.

**Statusy przykładowe:**
- `new`
- `selected`
- `draft_generated`
- `image_generated`
- `approved`
- `scheduled`
- `published`
- `rejected`

### 7.4 Moduł generowania treści

**Dla każdego tematu system musi wygenerować:**
- 3 hooki,
- 3 warianty captionu,
- 1–3 CTA,
- propozycję hashtagów,
- krótkie uzasadnienie, dlaczego dany wariant może działać.

**Treść ma być zgodna z:**
- językiem marki,
- tonem komunikacji,
- celem posta,
- wybraną niszą,
- grupą docelową.

**System ma obsłużyć typy treści:**
- pojedynczy post,
- karuzela,
- post edukacyjny,
- post problem-solution,
- post CTA / sprzedażowy.

### 7.5 Moduł generowania grafiki

**System musi:**
- tworzyć asset graficzny dla draftu,
- wspierać tryb szablonowy,
- wspierać generację graficzną na podstawie promptu,
- zapisywać ścieżkę do assetu,
- umożliwiać ponowną generację.

**Zalecenie MVP:**  
Zacząć od prostego systemu szablonów:
- duży nagłówek,
- tło,
- krótki tekst,
- branding.

Nie zaczynać od całkowicie losowej grafiki AI dla każdego posta.

### 7.6 Moduł akceptacji

**System musi:**
- wyświetlić draft treści,
- wyświetlić grafikę,
- pozwolić zatwierdzić,
- pozwolić odrzucić,
- pozwolić wygenerować wariant od nowa.

**Cel biznesowy:**  
Ograniczyć ryzyko publikacji słabych treści.

### 7.7 Moduł publikacji

**System musi:**
- przechowywać termin publikacji,
- obsługiwać publikację ręczną,
- docelowo obsługiwać automatyczną publikację,
- zapisywać wynik publikacji,
- obsługiwać retry w razie błędu.

**Warunek:**  
Auto-publikacja ma być uruchamiana dopiero po akceptacji jakości materiałów.

### 7.8 Moduł analityki

**System musi:**
- zapisać podstawowe metryki publikacji,
- przypisać wyniki do konkretnego posta,
- agregować wyniki po typie tematu,
- agregować wyniki po typie grafiki,
- agregować wyniki po CTA.

**Celem analityki jest:**
- ustalenie, które treści działają,
- poprawa scoringu tematów,
- poprawa scoringu formatów.

---

## 8. Architektura systemu

### 8.1 Architektura logiczna

System powinien składać się z następujących komponentów:

1. **API backend**
2. **panel administracyjny**
3. **moduł scoringu nisz**
4. **moduł monitoringu tematów**
5. **moduł generowania treści**
6. **moduł generowania grafiki**
7. **moduł publikacji**
8. **baza danych**
9. **scheduler / worker**
10. **moduł analityki**

### 8.2 Proponowany stack technologiczny

**Backend**
- Python
- FastAPI

**Baza danych**
- PostgreSQL

**Taski asynchroniczne / harmonogram**
- Celery lub APScheduler / RQ
- Redis jako broker, jeśli potrzebny

**Panel administracyjny**
- React / Next.js lub prosty panel administracyjny

**Storage grafik**
- lokalny storage na start
- później S3-compatible storage

**Integracje AI**
- model tekstowy do generacji captionów,
- model obrazowy do generacji assetów graficznych.

### 8.3 Proponowana struktura repo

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
  /docker
  /scripts

/docs
  SPEC.md
  AGENTS.md
```

---

## 9. Model danych

### 9.1 Encja: Niche
Pola przykładowe:
- `id`
- `name`
- `description`
- `status`
- `score_total`
- `score_monetization`
- `score_content_frequency`
- `score_competition`
- `score_fit`
- `created_at`
- `updated_at`

### 9.2 Encja: Topic
- `id`
- `niche_id`
- `title`
- `summary`
- `source_name`
- `source_url`
- `detected_at`
- `score`
- `status`

### 9.3 Encja: DraftPost
- `id`
- `topic_id`
- `post_type`
- `hook`
- `caption`
- `cta`
- `hashtags`
- `generation_notes`
- `status`
- `created_at`

### 9.4 Encja: ImageAsset
- `id`
- `draft_post_id`
- `file_path`
- `prompt_used`
- `asset_type`
- `status`

### 9.5 Encja: Publication
- `id`
- `draft_post_id`
- `scheduled_at`
- `published_at`
- `platform`
- `status`
- `external_post_id`
- `error_message`

### 9.6 Encja: PostMetrics
- `id`
- `publication_id`
- `reach`
- `impressions`
- `likes`
- `comments`
- `shares`
- `saves`
- `clicks`
- `collected_at`

---

## 10. Workflow biznesowy

### 10.1 Workflow wyboru niszy
1. użytkownik dodaje listę nisz,
2. system liczy scoring,
3. system pokazuje ranking,
4. użytkownik wybiera jedną aktywną niszę.

### 10.2 Workflow monitoringu
1. scheduler uruchamia monitoring,
2. system pobiera dane ze źródeł,
3. system normalizuje dane,
4. system usuwa duplikaty,
5. system nadaje score,
6. system zapisuje top tematy do kolejki.

### 10.3 Workflow generowania posta
1. temat przechodzi do obróbki,
2. generator tworzy warianty,
3. system zapisuje draft,
4. draft trafia do panelu.

### 10.4 Workflow generowania grafiki
1. draft zostaje zatwierdzony do etapu grafiki,
2. generator tworzy asset,
3. asset zostaje zapisany,
4. całość trafia do akceptacji.

### 10.5 Workflow publikacji
1. operator zatwierdza materiał,
2. system ustala termin,
3. publikacja jest wykonywana ręcznie lub automatycznie,
4. wynik zapisywany jest w bazie.

### 10.6 Workflow analityki
1. po publikacji system pobiera metryki,
2. metryki są zapisywane,
3. raport aktualizuje ocenę skuteczności tematów i formatów.

---

## 11. Reguły jakości contentu

System ma generować treści zgodnie z następującymi zasadami:

1. pierwsze zdanie ma zatrzymać uwagę,
2. caption ma być czytelny i konkretny,
3. treść ma być spójna z niszą,
4. CTA ma mieć jasny cel,
5. grafika ma być czytelna na mobile,
6. unikać przeładowania tekstem,
7. unikać generycznych, pustych treści.

**Każdy draft powinien być oceniany według:**
- siły hooka,
- jasności przekazu,
- zgodności z marką,
- potencjału zaangażowania,
- czytelności.

---

## 12. Reguły bezpieczeństwa i kontroli

1. system nie publikuje automatycznie bez możliwości wyłączenia tego trybu,
2. publikacja automatyczna musi mieć logi i retry,
3. każda operacja publikacji musi być zapisana,
4. błędy API muszą być logowane,
5. dostęp do tokenów i kluczy ma być realizowany przez zmienne środowiskowe,
6. system nie może przechowywać sekretów w repozytorium.

---

## 13. Roadmap wdrożenia

### Faza 1 — analiza i wybór niszy
**Zakres:**
- struktura repo,
- modele danych,
- scoring nisz,
- dashboard rankingu.

**Wynik:**
- jedna aktywna nisza.

### Faza 2 — monitoring tematów
**Zakres:**
- konektory źródeł,
- deduplikacja,
- scoring tematów,
- kolejka redakcyjna.

**Wynik:**
- regularna lista tematów.

### Faza 3 — generowanie draftów
**Zakres:**
- generator hooków,
- generator captionów,
- CTA,
- hashtagi,
- panel przeglądu.

**Wynik:**
- gotowe drafty do akceptacji.

### Faza 4 — grafika
**Zakres:**
- silnik szablonów,
- generator assetów,
- zapis i powiązanie z draftami.

**Wynik:**
- gotowy materiał wizualny.

### Faza 5 — publikacja
**Zakres:**
- harmonogram,
- integracja publikacji,
- statusy,
- logowanie błędów,
- retry.

**Wynik:**
- publikacja ręczna lub automatyczna.

### Faza 6 — analityka i optymalizacja
**Zakres:**
- pobór metryk,
- raporty,
- feedback loop do scoringu.

**Wynik:**
- system uczy się, co działa najlepiej.

---

## 14. Kryteria sukcesu MVP

MVP uznajemy za użyteczne, jeśli:

1. system potrafi wskazać ranking nisz,
2. system regularnie zapisuje tematy do kolejki,
3. system generuje drafty postów dobrej jakości,
4. system generuje przynajmniej podstawową grafikę,
5. operator może zatwierdzić materiał,
6. post może zostać opublikowany,
7. można zapisać i przeanalizować podstawowe wyniki.

---

## 15. Wymagania dla Codex

Codex ma być używany do:
- zaprojektowania architektury,
- stworzenia struktury repo,
- implementacji modułów,
- przygotowania testów,
- budowy panelu administracyjnego,
- refaktoryzacji,
- tworzenia dokumentacji technicznej.

Codex nie ma być traktowany jako trwały silnik produkcyjny, tylko jako narzędzie do zbudowania systemu.

---

## 16. Instrukcja dla Codex — pierwszy zakres prac

### Brief dla Codex
Zaprojektuj i zbuduj MVP systemu do:
1. oceny i rankingu nisz dla Instagrama,
2. wyboru jednej aktywnej niszy,
3. monitoringu tematów w tej niszy,
4. budowy kolejki redakcyjnej,
5. generowania draftów postów,
6. generowania podstawowych grafik,
7. akceptacji materiału przed publikacją.

### Wymagania techniczne
- backend: Python + FastAPI
- baza danych: PostgreSQL
- panel admina: prosty panel webowy
- architektura modułowa
- testy jednostkowe dla scoringu i generatorów
- plik `AGENTS.md` z instrukcjami uruchomienia
- plik `.env.example`
- Docker Compose do uruchomienia lokalnego
- czytelna struktura repo

### Wymagania jakościowe
- kod ma być modularny,
- modele danych mają być jawne,
- endpointy mają być czytelne,
- komponenty mają być gotowe do dalszej rozbudowy,
- publikacja automatyczna nie jest wymagana w pierwszym sprincie.

---

## 17. Priorytety wdrożenia

### Priorytet wysoki
- scoring nisz,
- kolejka tematów,
- drafty,
- panel akceptacji.

### Priorytet średni
- generowanie grafik,
- harmonogram publikacji.

### Priorytet niższy na start
- pełna auto-publikacja,
- zaawansowany feedback loop,
- wielokontowość.

---

## 18. Decyzja końcowa dla wersji v1

Wersja v1 ma być systemem, który:
- wybiera niszę,
- monitoruje ją,
- generuje drafty i podstawowe grafiki,
- oddaje człowiekowi kontrolę nad publikacją.

To jest prawidłowy pierwszy krok.  
Pełna automatyzacja publikacji ma sens dopiero wtedy, gdy jakość treści została zweryfikowana w praktyce.
