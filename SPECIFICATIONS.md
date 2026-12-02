# SPECIFICATIONS.md — Sistema Tasks_app (v3.0)

## 1. Visió General
Tasks_app és una eina CLI lleugera per ajudar als estudiants a gestionar les seves tasques acadèmiques diàries.

## 2. User Stories (Històries d'Usuari)
### Iteració 1 (Sprint 1)
- US-01: Com a estudiant, vull afegir una tasca amb títol i assignatura per recordar els meus deures.
- US-02: Com a estudiant, vull veure la llista de tasques pendents per organitzar el meu temps.

### Iteració 2 (Sprint 2)
- US-03: Com a estudiant, vull indicar una data límit opcional en crear una tasca per controlar els terminis d'entrega.
- US-04: Com a estudiant, vull modificar els atributs d'una tasca existent per corregir errors en el títol, l'assignatura o la data límit.
- US-05: Com a estudiant, vull marcar una tasca com a completada per portar el seguiment del treball fet.
- US-06: Com a estudiant, vull veure etiquetes d'avís ([CADUCADA] o [URGENT]) al llistat de tasques pendents per prioritzar les entregues properes.

### Iteració 3 (Sprint 3)
- US-07: Com a estudiant, vull consultar un resum estadístic de les meves tasques (totals, pendents, completades, caducades i urgents) per tenir una visió global de la meva càrrega acadèmica.
- US-08: Com a estudiant, vull filtrar el llistat de tasques per assignatura per centrar-me en una matèria concreta.
- US-09: Com a estudiant, vull cercar tasques per paraula clau al títol per localitzar ràpidament una entrega o examen.

## 3. Model de Dades (Mermaid)
### Iteració 1 (Sprint 1)
```mermaid
classDiagram
    class Tasca {
        +int id
        +string títol
        +string assignatura
        +string estat
    }
```
### Iteració 2 (Sprint 2)
```mermaid
classDiagram
    class Tasca {
        +int id
        +string títol
        +string assignatura
        +string estat
        +string data_limit
    }
```

## 4. Requisits
### Iteració 1 (Sprint 1)
- RF-01 : El sistema tasks_app ha de guardar les tasques en un fitxer JSON de persistència local.
- RF-02 : Si el fitxer `data/tasks.json` no existeix, el sistema tasks_app ha de crear `data/tasks.json`  inicialitzat amb una llista JSON buida ([])
- RF-03 : El sistema tasks_app ha de proveir a l'estudiant la capacitat de crear una nova tasca amb estat 'pendent' mitjançant el comandament add --title <títol> --subject <assignatura>.
- RF-04: El sistema tasks_app ha de proveir a l’estudiant la capacitat de visualitzar totes les tasques registrades (incloent-hi el seu ID, títol, assignatura i estat) mitjançant el comandament list.

### Iteració 2 (Sprint 2)
- RF-04 (Ampliat): El sistema `tasks_app` ha de proveir a l'estudiant la capacitat de visualitzar totes les tasques registrades (incloent-hi el seu ID, títol, assignatura, estat i, si en té, la seva data límit en format `(data límit: YYYY-MM-DD)`) mitjançant el comandament `list`.
- RF-05: El sistema `tasks_app` ha de proveir a l'estudiant la capacitat d'assignar opcionalment una data límit en format `YYYY-MM-DD` en crear una tasca mitjançant l'opció `--due YYYY-MM-DD` del comandament `add` (desant `null` si no s'especifica).
- RF-06: Si la data proporcionada a l'opció `--due` no segueix el format vàlid `YYYY-MM-DD`, el sistema `tasks_app` ha de mostrar a l'estudiant el missatge `Error: Format de data invàlid. Utilitza YYYY-MM-DD.` sense registrar cap canvi.
- RF-07: El sistema `tasks_app` ha de proveir a l'estudiant la capacitat de modificar el títol (`--title`), l'assignatura (`--subject`) o la data límit (`--due`) d'una tasca existent identificada pel seu identificador mitjançant el comandament `edit --id <ID> [--title <títol>] [--subject <assignatura>] [--due YYYY-MM-DD]`.
- RF-08: Si l'identificador `<ID>` indicat als comandaments `edit` o `complete` no existeix al fitxer `data/tasks.json`, el sistema `tasks_app` ha de mostrar a l'estudiant el missatge `Error: No s'ha trobat cap tasca amb ID <ID>.`.
- RF-09: El sistema `tasks_app` ha de proveir a l'estudiant la capacitat de marcar una tasca existent com a `completada` mitjançant el comandament `complete --id <ID>`.
- RF-10: Tan aviat com l'estudiant executa el comandament `list` i una tasca en estat `pendent` té una data límit estrictament anterior a la data actual del sistema (`data_limit < avui`), el sistema `tasks_app` ha de mostrar a l'estudiant l'etiqueta `[CADUCADA]` al final de la línia de la tasca.
- RF-11: Tan aviat com l'estudiant executa el comandament `list` i una tasca en estat `pendent` té una data límit igual o posterior a la data actual però inferior a 7 dies (`0 <= data_limit - avui < 7 dies`), el sistema `tasks_app` ha de mostrar a l'estudiant l'etiqueta `[URGENT]` al final de la línia de la tasca.

### Iteració 3 (Sprint 3)
- RF-04 (Ampliat v3): El sistema `tasks_app` ha de proveir a l'estudiant la capacitat de visualitzar totes les tasques registrades o un subconjunt filtrat mitjançant el comandament `list [--summary] [--subject <assignatura>] [--keyword <paraula>]`.
- RF-12: El sistema `tasks_app` ha de proveir a l'estudiant la capacitat de visualitzar un resum estadístic amb el recompte de tasques totals, pendents, completades, caducades i urgents mitjançant l'opció `--summary` del comandament `list`.
- RF-13: El sistema `tasks_app` ha de proveir a l'estudiant la capacitat de filtrar les tasques llistades per una assignatura concreta (comparació sense distingir majúscules ni minúscules) mitjançant l'opció `--subject <assignatura>` del comandament `list`.
- RF-14: El sistema `tasks_app` ha de proveir a l'estudiant la capacitat de filtrar les tasques llistades segons una paraula clau continguda al títol (comparació sense distingir majúscules ni minúscules) mitjançant l'opció `--keyword <paraula>` del comandament `list`.
- RF-15: Si no existeix cap tasca que compleixi els criteris de filtratge indicats a `--subject` o `--keyword`, el sistema `tasks_app` ha de mostrar a l'estudiant el missatge `No s'han trobat tasques amb els criteris indicats.`.

## 5. Criteris d’acceptació i proves (Gherkin scenarios)
### Iteració 1 (Sprint 1)
- GS-01: Creació correcta d'una tasca
  Atès que la base de dades JSON no conté encara tasques
  quan l’estudiant executa `python src/tasks_app.py add --title 'Pràctica 1' --subject 'RS'
  aleshores el sistema confirma `Tasca [ID: 1] creada amb èxit`
  i la tasca queda registrada al fitxer `data/tasks.json`.

- GS-02: Llistat de tasques quan `data/tasks.json` no conté registres 
  Atès que la base de dades JSON no conté encara tasques
  quan l’estudiant executa `python src/tasks_app.py list`
  aleshores el sistema mostra `Registre de tasques buit.` 

- GS-03: Llistat de tasques quan data/tasks.json conté registres
  Atès que el fitxer `data/tasks.json` conté les següents tasques:
    | id | títol          | assignatura | estat   |
    | 1  | Pràctica 1     | RS          | pendent |
    | 2  | Examen parcial | SO          | pendent |
  quan l’estudiant executa `python src/tasks_app.py list`
  aleshores el sistema mostra per pantalla:
    "[1] Pràctica 1 (RS) - estat: pendent"
    "[2] Examen parcial (SO) - estat: pendent"


- GS-04: Assignació correlativa d'ID en afegir múltiples tasques
  Atès que el fitxer `data/tasks.json` conté les següents tasques:
    | id | títol      | assignatura | estat   |
    | 1  | Pràctica 1 | RS          | pendent |
  quan l’estudiant executa `python src/tasks_app.py add --title 'Examen parcial' --subject 'SO'`
  aleshores el sistema confirma `Tasca [ID: 2] creada amb èxit`
  i el fitxer `data/tasks.json` conté ambdues tasques amb ID 1 i ID 2 respectivament.

- GS-05: Error en intentar afegir una tasca amb el títol buit
  Atès que la base de dades JSON no conté encara tasques
  quan l’estudiant executa `python src/tasks_app.py add --title '' --subject 'RS'`
  aleshores el sistema mostra `Error: El títol és obligatori.`
  i el fitxer `data/tasks.json` no conté cap registre.

- GS-06: Error en intentar afegir una tasca amb l'assignatura buida
  Atès que la base de dades JSON no conté encara tasques
  quan l’estudiant executa `python src/tasks_app.py add --title 'Pràctica 1' --subject ''`
  aleshores el sistema mostra `Error: L'assignatura és obligatòria.`
  i el fitxer `data/tasks.json` no conté cap registre.

- GS-07: Error en intentar afegir una tasca amb el títol i l'assignatura buits
  Atès que la base de dades JSON no conté encara tasques
  quan l’estudiant executa `python src/tasks_app.py add --title '' --subject ''`
  aleshores el sistema mostra `Error: El títol i l'assignatura són obligatoris.`
  i el fitxer `data/tasks.json` no conté cap registre.


### Iteració 2 (Sprint 2)
- GS-08: Creació d'una tasca amb data límit vàlida (RF-05)
  Atès que la base de dades JSON no conté encara tasques
  quan l'estudiant executa `python3 src/tasks_app.py add --title 'Pràctica 2' --subject 'RS' --due 2026-12-20`
  aleshores el sistema confirma `Tasca [ID: 1] creada amb èxit`
  i la tasca queda registrada al fitxer `data/tasks.json` amb `data_limit` igual a `"2026-12-20"`.

- GS-09: Error en crear una tasca amb format de data invàlid (RF-06)
  Atès que la base de dades JSON no conté encara tasques
  quan l'estudiant executa `python3 src/tasks_app.py add --title 'Pràctica 2' --subject 'RS' --due 20/12/2026`
  aleshores el sistema mostra `Error: Format de data invàlid. Utilitza YYYY-MM-DD.`
  i el fitxer `data/tasks.json` no conté cap registre.

- GS-10: Modificació dels atributs d'una tasca existent (RF-07)
  Atès que el fitxer `data/tasks.json` conté la tasca:
    | id | títol      | assignatura | estat   | data_limit |
    | 1  | Pràctica 1 | RS          | pendent | null       |
  quan l'estudiant executa `python3 src/tasks_app.py edit --id 1 --title 'Pràctica 1 corregida' --due 2026-12-15`
  aleshores el sistema confirma `Tasca [ID: 1] actualitzada amb èxit`
  i el fitxer `data/tasks.json` actualitza el títol a `"Pràctica 1 corregida"` i `data_limit` a `"2026-12-15"`.

- GS-11: Error en intentar editar una tasca amb un ID inexistent (RF-08)
  Atès que la base de dades JSON no conté cap tasca amb ID 99
  quan l'estudiant executa `python3 src/tasks_app.py edit --id 99 --title 'Nou títol'`
  aleshores el sistema mostra `Error: No s'ha trobat cap tasca amb ID 99.`.

- GS-12: Marcar una tasca com a completada (RF-09)
  Atès que el fitxer `data/tasks.json` conté la tasca:
    | id | títol      | assignatura | estat   | data_limit |
    | 1  | Pràctica 1 | RS          | pendent | null       |
  quan l'estudiant executa `python3 src/tasks_app.py complete --id 1`
  aleshores el sistema confirma `Tasca [ID: 1] marcada com a completada`
  i el fitxer `data/tasks.json` actualitza l'estat de la tasca 1 a `"completada"`.

- GS-13: Error en intentar completar una tasca amb un ID inexistent (RF-08)
  Atès que la base de dades JSON no conté cap tasca amb ID 99
  quan l'estudiant executa `python3 src/tasks_app.py complete --id 99`
  aleshores el sistema mostra `Error: No s'ha trobat cap tasca amb ID 99.`.

- GS-14: Llistat de tasques pendents amb etiquetes [CADUCADA] i [URGENT] (RF-04 (Ampliat), RF-10, RF-11)
  Atès que la data actual del sistema és `2026-12-10` i el fitxer `data/tasks.json` conté les següents tasques:
    | id | títol          | assignatura | estat      | data_limit |
    | 1  | Entrega antiga | RS          | pendent    | 2026-12-05 |
    | 2  | Examen proper  | SO          | pendent    | 2026-12-14 |
    | 3  | Projecte final | BD          | pendent    | 2026-12-25 |
    | 4  | Tasca feta     | RS          | completada | 2026-12-01 |
  quan l'estudiant executa `python3 src/tasks_app.py list`
  aleshores el sistema mostra per pantalla:
    "[1] Entrega antiga (RS) - estat: pendent (data límit: 2026-12-05) [CADUCADA]"
    "[2] Examen proper (SO) - estat: pendent (data límit: 2026-12-14) [URGENT]"
    "[3] Projecte final (BD) - estat: pendent (data límit: 2026-12-25)"
    "[4] Tasca feta (RS) - estat: completada (data límit: 2026-12-01)"

### Iteració 3 (Sprint 3)
- GS-15: Visualització del resum estadístic de tasques (RF-12)
  Atès que la data actual del sistema és `2026-12-10` i el fitxer `data/tasks.json` conté les següents tasques:
    | id | títol          | assignatura | estat      | data_limit |
    | 1  | Entrega antiga | RS          | pendent    | 2026-12-05 |
    | 2  | Examen proper  | SO          | pendent    | 2026-12-14 |
    | 3  | Projecte final | BD          | pendent    | 2026-12-25 |
    | 4  | Tasca feta     | RS          | completada | 2026-12-01 |
  quan l'estudiant executa `python3 src/tasks_app.py list --summary`
  aleshores el sistema mostra per pantalla:
    "Resum de tasques:"
    "- Total: 4"
    "- Pendents: 3"
    "- Completades: 1"
    "- Caducades: 1"
    "- Urgents: 1"

- GS-16: Resum estadístic quan el registre de tasques és buit (RF-12)
  Atès que la base de dades JSON no conté encara tasques
  quan l'estudiant executa `python3 src/tasks_app.py list --summary`
  aleshores el sistema mostra per pantalla:
    "Resum de tasques:"
    "- Total: 0"
    "- Pendents: 0"
    "- Completades: 0"
    "- Caducades: 0"
    "- Urgents: 0"

- GS-17: Filtratge de tasques per assignatura (RF-13)
  Atès que la data actual del sistema és `2026-12-10` i el fitxer `data/tasks.json` conté les següents tasques:
    | id | títol          | assignatura | estat      | data_limit |
    | 1  | Entrega antiga | RS          | pendent    | 2026-12-05 |
    | 2  | Examen proper  | SO          | pendent    | 2026-12-14 |
    | 4  | Tasca feta     | RS          | completada | 2026-12-01 |
  quan l'estudiant executa `python3 src/tasks_app.py list --subject rs`
  aleshores el sistema mostra per pantalla únicament:
    "[1] Entrega antiga (RS) - estat: pendent (data límit: 2026-12-05) [CADUCADA]"
    "[4] Tasca feta (RS) - estat: completada (data límit: 2026-12-01)"

- GS-18: Filtratge de tasques per paraula clau al títol (RF-14)
  Atès que la data actual del sistema és `2026-12-10` i el fitxer `data/tasks.json` conté les següents tasques:
    | id | títol             | assignatura | estat   | data_limit |
    | 1  | Pràctica 1 SDD    | RS          | pendent | null       |
    | 2  | Examen parcial SO | SO          | pendent | 2026-12-14 |
    | 3  | Pràctica 2 SDD    | RS          | pendent | 2026-12-25 |
  quan l'estudiant executa `python3 src/tasks_app.py list --keyword pràctica`
  aleshores el sistema mostra per pantalla únicament:
    "[1] Pràctica 1 SDD (RS) - estat: pendent"
    "[3] Pràctica 2 SDD (RS) - estat: pendent (data límit: 2026-12-25)"

- GS-19: Filtratge combinat per assignatura i paraula clau (RF-13, RF-14)
  Atès que el fitxer `data/tasks.json` conté les següents tasques:
    | id | títol          | assignatura | estat   | data_limit |
    | 1  | Pràctica 1 SDD | RS          | pendent | null       |
    | 2  | Pràctica 1 SO  | SO          | pendent | null       |
  quan l'estudiant executa `python3 src/tasks_app.py list --subject RS --keyword Pràctica`
  aleshores el sistema mostra per pantalla únicament:
    "[1] Pràctica 1 SDD (RS) - estat: pendent"

- GS-20: Missatge informatiu quan cap tasca coincideix amb els filtres (RF-15)
  Atès que el fitxer `data/tasks.json` conté la tasca:
    | id | títol      | assignatura | estat   | data_limit |
    | 1  | Pràctica 1 | RS          | pendent | null       |
  quan l'estudiant executa `python3 src/tasks_app.py list --subject BD`
  aleshores el sistema mostra `No s'han trobat tasques amb els criteris indicats.`.