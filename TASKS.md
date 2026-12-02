\# TASKS.md - Tasks\_app



\## Increment 1: MVP - Creació i Llistat de Tasques

Objectiu: Tenir una versió CLI funcional per afegir i consultar tasques en JSON.



\### Tasques d'Execució:

\- \[x] Tasca 1.1: Crear estructura de directoris (`src/`, `test/`, `data/`) i fitxer `data/tasks.json` inicial. (Requisits RF-01 i RF-02) 

\- \[x] Tasca 1.2: Implementar model de dades `Task` a `src/models.py` amb mètodes de serialització JSON.

\- \[x] Tasca 1.3: Desenvolupar Tasks\_app a `src/tasks\_app.py` amb opcions `add` i `list`.(Requisits RF-03 i RF-04)

\- \[x] Tasca 1.4: Crear test d'integració a `test/test\_tasks\_app.py` segons els escenaris GS-01, GS-02 i GS-03.

\- \[x] Tasca 1.5: Validar execució amb OpenCode i verificar que tots els tests passen (`python3 -m pytest test`).

\- \[x] Tasca 1.6: Actualitzar `src/tasks_app.py` per validar que el títol i l'assignatura no estiguin buits i mostrar els missatges d'error corresponents (RF-03).

\- \[x] Tasca 1.7: Actualitzar `test/test_tasks_app.py` per cobrir els escenaris GS-04, GS-05, GS-06 i GS-07 i validar tota la bateria amb `python3 -m pytest test` (RF-03).



\## Increment 2: Dates Límit, Edició i Avisos d'Urgència
Objectiu: Ampliar el model de dades amb `data_limit`, permetre editar i completar tasques per ID i mostrar etiquetes `[CADUCADA]` i `[URGENT]` al llistat.

\### Tasques d'Execució:
\- \[x] Tasca 2.1: Actualitzar el model `Tasca` a `src/models.py` per suportar l'atribut opcional `data_limit` (`str | None`, per defecte `None`) mantenint compatibilitat amb registres JSON antics sense aquest camp. (Requisit RF-05)
\- \[x] Tasca 2.2: Actualitzar el comandament `add` a `src/tasks_app.py` per acceptar `--due YYYY-MM-DD` i validar el format de data amb `datetime.strptime`. (Requisits RF-05 i RF-06)
\- \[x] Tasca 2.3: Implementar el comandament `edit --id <ID>` a `src/tasks_app.py` per actualitzar selectivament `--title`, `--subject` i `--due` amb validació d'ID i format de data. (Requisits RF-06, RF-07 i RF-08)
\- \[x] Tasca 2.4: Implementar el comandament `complete --id <ID>` a `src/tasks_app.py` per canviar l'estat de la tasca a `completada` amb validació d'ID. (Requisits RF-08 i RF-09)
\- \[x] Tasca 2.5: Actualitzar el comandament `list` a `src/tasks_app.py` per mostrar la data límit (si existeix) i afegir les etiquetes `[CADUCADA]` i `[URGENT]` a les tasques pendents segons la data actual. (Requisits RF-04 (Ampliat), RF-10 i RF-11)
\- \[x] Tasca 2.6: Afegir els tests d'integració per als escenaris GS-08 a GS-14 a `test/test_tasks_app.py` (incloent-hi control de la data actual per provar `[CADUCADA]` i `[URGENT]`) i validar tota la bateria amb `python3 -m pytest test`. (Requisits RF-04 (Ampliat) a RF-11)



\## Increment 3: Modes de Llistat Avançats (Resum i Filtratge)
Objectiu: Ampliar el comandament `list` amb modes de resum estadístic (`--summary`) i filtratge per assignatura (`--subject`) i paraula clau al títol (`--keyword`).

### Tasques d'Execució:
\- \[x] Tasca 3.1: Implementar la funció de càlcul d'estadístiques i l'opció `list --summary` a `src/tasks_app.py` per mostrar el recompte total, pendents, completades, caducades i urgents (incloent-hi registre buit). (Requisits RF-04 (Ampliat v3) i RF-12)
\- \[x] Tasca 3.2: Afegir l'opció `list --subject <assignatura>` a `src/tasks_app.py` per filtrar tasques per assignatura (sense distingir majúscules ni minúscules). (Requisits RF-04 (Ampliat v3) i RF-13)
\- \[x] Tasca 3.3: Afegir l'opció `list --keyword <paraula>` a `src/tasks_app.py` per filtrar tasques per paraula clau al títol (sense distingir majúscules ni minúscules), permetent combinar-la amb `--subject` i mostrant `No s'han trobat tasques amb els criteris indicats.` si no hi ha coincidències. (Requisits RF-04 (Ampliat v3), RF-14 i RF-15)
\- \[ ] Tasca 3.4: Afegir els tests d'integració per als escenaris GS-15 a GS-20 a `test/test_tasks_app.py` i validar tota la bateria de proves amb `python3 -m pytest test`. (Requisits RF-04 (Ampliat v3) i RF-12 a RF-15)