import json
import os
import subprocess
import sys
from pathlib import Path

ARREL = Path(__file__).resolve().parent.parent
APP = ARREL / "src" / "tasks_app.py"


def executar(tmp_path, *arguments, entorn=None):
    entorn_complet = os.environ.copy()
    if entorn:
        entorn_complet.update(entorn)
    resultat = subprocess.run(
        [sys.executable, str(APP), *arguments],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=True,
        env=entorn_complet,
    )
    return resultat.stdout.strip()


def llegir_tasques(tmp_path):
    fitxer = tmp_path / "data" / "tasks.json"
    return json.loads(fitxer.read_text(encoding="utf-8"))


def test_crear_tasca(tmp_path):
    sortida = executar(
        tmp_path, "add", "--title", "Pràctica 1", "--subject", "RS"
    )
    assert sortida == "Tasca [ID: 1] creada amb èxit"
    assert llegir_tasques(tmp_path) == [
        {
            "id": 1,
            "titol": "Pràctica 1",
            "assignatura": "RS",
            "estat": "pendent",
        }
    ]


def test_llistat_buit(tmp_path):
    assert executar(tmp_path, "list") == "Registre de tasques buit."
    assert llegir_tasques(tmp_path) == []


def escriure_tasques(tmp_path, tasques):
    fitxer = tmp_path / "data" / "tasks.json"
    fitxer.parent.mkdir(parents=True, exist_ok=True)
    fitxer.write_text(
        json.dumps(tasques, ensure_ascii=False),
        encoding="utf-8",
    )


def test_llistat_amb_tasques(tmp_path):
    escriure_tasques(
        tmp_path,
        [
            {
                "id": 1,
                "titol": "Pràctica 1",
                "assignatura": "RS",
                "estat": "pendent",
            },
            {
                "id": 2,
                "titol": "Examen parcial",
                "assignatura": "SO",
                "estat": "pendent",
            },
        ],
    )
    assert executar(tmp_path, "list") == (
        "[1] Pràctica 1 (RS) - estat: pendent\n"
        "[2] Examen parcial (SO) - estat: pendent"
    )


def test_assignacio_correlativa_id(tmp_path):
    escriure_tasques(
        tmp_path,
        [
            {
                "id": 1,
                "titol": "Pràctica 1",
                "assignatura": "RS",
                "estat": "pendent",
            }
        ],
    )
    sortida = executar(
        tmp_path, "add", "--title", "Examen parcial", "--subject", "SO"
    )
    assert sortida == "Tasca [ID: 2] creada amb èxit"
    assert llegir_tasques(tmp_path) == [
        {
            "id": 1,
            "titol": "Pràctica 1",
            "assignatura": "RS",
            "estat": "pendent",
        },
        {
            "id": 2,
            "titol": "Examen parcial",
            "assignatura": "SO",
            "estat": "pendent",
        },
    ]


def test_error_titol_buit(tmp_path):
    sortida = executar(tmp_path, "add", "--title", "", "--subject", "RS")
    assert sortida == "Error: El títol és obligatori."
    assert llegir_tasques(tmp_path) == []


def test_error_assignatura_buida(tmp_path):
    sortida = executar(
        tmp_path, "add", "--title", "Pràctica 1", "--subject", ""
    )
    assert sortida == "Error: L'assignatura és obligatòria."
    assert llegir_tasques(tmp_path) == []


def test_error_titol_i_assignatura_buits(tmp_path):
    sortida = executar(tmp_path, "add", "--title", "", "--subject", "")
    assert sortida == "Error: El títol i l'assignatura són obligatoris."
    assert llegir_tasques(tmp_path) == []


def test_crear_tasca_amb_data_limit(tmp_path):
    sortida = executar(
        tmp_path,
        "add",
        "--title",
        "Pràctica 2",
        "--subject",
        "RS",
        "--due",
        "2026-12-20",
    )
    assert sortida == "Tasca [ID: 1] creada amb èxit"
    assert llegir_tasques(tmp_path) == [
        {
            "id": 1,
            "titol": "Pràctica 2",
            "assignatura": "RS",
            "estat": "pendent",
            "data_limit": "2026-12-20",
        }
    ]


def test_error_format_data_invalid(tmp_path):
    sortida = executar(
        tmp_path,
        "add",
        "--title",
        "Pràctica 2",
        "--subject",
        "RS",
        "--due",
        "20/12/2026",
    )
    assert sortida == "Error: Format de data invàlid. Utilitza YYYY-MM-DD."
    assert llegir_tasques(tmp_path) == []


def test_editar_tasca(tmp_path):
    escriure_tasques(
        tmp_path,
        [
            {
                "id": 1,
                "titol": "Pràctica 1",
                "assignatura": "RS",
                "estat": "pendent",
                "data_limit": None,
            }
        ],
    )
    sortida = executar(
        tmp_path,
        "edit",
        "--id",
        "1",
        "--title",
        "Pràctica 1 corregida",
        "--due",
        "2026-12-15",
    )
    assert sortida == "Tasca [ID: 1] actualitzada amb èxit"
    assert llegir_tasques(tmp_path) == [
        {
            "id": 1,
            "titol": "Pràctica 1 corregida",
            "assignatura": "RS",
            "estat": "pendent",
            "data_limit": "2026-12-15",
        }
    ]


def test_error_editar_id_inexistent(tmp_path):
    sortida = executar(
        tmp_path, "edit", "--id", "99", "--title", "Nou títol"
    )
    assert sortida == "Error: No s'ha trobat cap tasca amb ID 99."


def test_completar_tasca(tmp_path):
    escriure_tasques(
        tmp_path,
        [
            {
                "id": 1,
                "titol": "Pràctica 1",
                "assignatura": "RS",
                "estat": "pendent",
                "data_limit": None,
            }
        ],
    )
    sortida = executar(tmp_path, "complete", "--id", "1")
    assert sortida == "Tasca [ID: 1] marcada com a completada"
    assert llegir_tasques(tmp_path)[0]["estat"] == "completada"


def test_error_completar_id_inexistent(tmp_path):
    sortida = executar(tmp_path, "complete", "--id", "99")
    assert sortida == "Error: No s'ha trobat cap tasca amb ID 99."


def test_llistat_amb_avisos(tmp_path):
    escriure_tasques(
        tmp_path,
        [
            {
                "id": 1,
                "titol": "Entrega antiga",
                "assignatura": "RS",
                "estat": "pendent",
                "data_limit": "2026-12-05",
            },
            {
                "id": 2,
                "titol": "Examen proper",
                "assignatura": "SO",
                "estat": "pendent",
                "data_limit": "2026-12-14",
            },
            {
                "id": 3,
                "titol": "Projecte final",
                "assignatura": "BD",
                "estat": "pendent",
                "data_limit": "2026-12-25",
            },
            {
                "id": 4,
                "titol": "Tasca feta",
                "assignatura": "RS",
                "estat": "completada",
                "data_limit": "2026-12-01",
            },
        ],
    )
    sortida = executar(
        tmp_path, "list", entorn={"TASKS_APP_AVUI": "2026-12-10"}
    )
    assert sortida == (
        "[1] Entrega antiga (RS) - estat: pendent "
        "(data límit: 2026-12-05) [CADUCADA]\n"
        "[2] Examen proper (SO) - estat: pendent "
        "(data límit: 2026-12-14) [URGENT]\n"
        "[3] Projecte final (BD) - estat: pendent "
        "(data límit: 2026-12-25)\n"
        "[4] Tasca feta (RS) - estat: completada "
        "(data límit: 2026-12-01)"
    )


def test_resum_estadistic(tmp_path):
    escriure_tasques(
        tmp_path,
        [
            {
                "id": 1,
                "titol": "Entrega antiga",
                "assignatura": "RS",
                "estat": "pendent",
                "data_limit": "2026-12-05",
            },
            {
                "id": 2,
                "titol": "Examen proper",
                "assignatura": "SO",
                "estat": "pendent",
                "data_limit": "2026-12-14",
            },
            {
                "id": 3,
                "titol": "Projecte final",
                "assignatura": "BD",
                "estat": "pendent",
                "data_limit": "2026-12-25",
            },
            {
                "id": 4,
                "titol": "Tasca feta",
                "assignatura": "RS",
                "estat": "completada",
                "data_limit": "2026-12-01",
            },
        ],
    )
    sortida = executar(
        tmp_path,
        "list",
        "--summary",
        entorn={"TASKS_APP_AVUI": "2026-12-10"},
    )
    assert sortida == (
        "Resum de tasques:\n"
        "- Total: 4\n"
        "- Pendents: 3\n"
        "- Completades: 1\n"
        "- Caducades: 1\n"
        "- Urgents: 1"
    )


def test_resum_buit(tmp_path):
    sortida = executar(tmp_path, "list", "--summary")
    assert sortida == (
        "Resum de tasques:\n"
        "- Total: 0\n"
        "- Pendents: 0\n"
        "- Completades: 0\n"
        "- Caducades: 0\n"
        "- Urgents: 0"
    )


def test_filtrar_per_assignatura(tmp_path):
    escriure_tasques(
        tmp_path,
        [
            {
                "id": 1,
                "titol": "Entrega antiga",
                "assignatura": "RS",
                "estat": "pendent",
                "data_limit": "2026-12-05",
            },
            {
                "id": 2,
                "titol": "Examen proper",
                "assignatura": "SO",
                "estat": "pendent",
                "data_limit": "2026-12-14",
            },
            {
                "id": 4,
                "titol": "Tasca feta",
                "assignatura": "RS",
                "estat": "completada",
                "data_limit": "2026-12-01",
            },
        ],
    )
    sortida = executar(
        tmp_path,
        "list",
        "--subject",
        "rs",
        entorn={"TASKS_APP_AVUI": "2026-12-10"},
    )
    assert sortida == (
        "[1] Entrega antiga (RS) - estat: pendent "
        "(data límit: 2026-12-05) [CADUCADA]\n"
        "[4] Tasca feta (RS) - estat: completada "
        "(data límit: 2026-12-01)"
    )


def test_filtrar_per_paraula_clau(tmp_path):
    escriure_tasques(
        tmp_path,
        [
            {
                "id": 1,
                "titol": "Pràctica 1 SDD",
                "assignatura": "RS",
                "estat": "pendent",
                "data_limit": None,
            },
            {
                "id": 2,
                "titol": "Examen parcial SO",
                "assignatura": "SO",
                "estat": "pendent",
                "data_limit": "2026-12-14",
            },
            {
                "id": 3,
                "titol": "Pràctica 2 SDD",
                "assignatura": "RS",
                "estat": "pendent",
                "data_limit": "2026-12-25",
            },
        ],
    )
    sortida = executar(
        tmp_path,
        "list",
        "--keyword",
        "pràctica",
        entorn={"TASKS_APP_AVUI": "2026-12-10"},
    )
    assert sortida == (
        "[1] Pràctica 1 SDD (RS) - estat: pendent\n"
        "[3] Pràctica 2 SDD (RS) - estat: pendent "
        "(data límit: 2026-12-25)"
    )


def test_filtrar_combinat(tmp_path):
    escriure_tasques(
        tmp_path,
        [
            {
                "id": 1,
                "titol": "Pràctica 1 SDD",
                "assignatura": "RS",
                "estat": "pendent",
                "data_limit": None,
            },
            {
                "id": 2,
                "titol": "Pràctica 1 SO",
                "assignatura": "SO",
                "estat": "pendent",
                "data_limit": None,
            },
        ],
    )
    sortida = executar(
        tmp_path,
        "list",
        "--subject",
        "RS",
        "--keyword",
        "Pràctica",
    )
    assert sortida == "[1] Pràctica 1 SDD (RS) - estat: pendent"


def test_filtres_sense_coincidencies(tmp_path):
    escriure_tasques(
        tmp_path,
        [
            {
                "id": 1,
                "titol": "Pràctica 1",
                "assignatura": "RS",
                "estat": "pendent",
                "data_limit": None,
            }
        ],
    )
    sortida = executar(tmp_path, "list", "--subject", "BD")
    assert sortida == (
        "No s'han trobat tasques amb els criteris indicats."
    )
