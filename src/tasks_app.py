import argparse
import json
from datetime import datetime
from pathlib import Path

try:
    from models import Task
except ImportError:
    from src.models import Task

FITXER_TASQUES = Path("data") / "tasks.json"


def carregar_tasques():
    FITXER_TASQUES.parent.mkdir(parents=True, exist_ok=True)
    if not FITXER_TASQUES.exists():
        desar_tasques([])
    with FITXER_TASQUES.open(encoding="utf-8") as fitxer:
        return json.load(fitxer)


def desar_tasques(tasques):
    FITXER_TASQUES.parent.mkdir(parents=True, exist_ok=True)
    with FITXER_TASQUES.open("w", encoding="utf-8") as fitxer:
        json.dump(tasques, fitxer, ensure_ascii=False, indent=2)
        fitxer.write("\n")


def validar_data_limit(data_limit):
    if data_limit is None:
        return
    try:
        data = datetime.strptime(data_limit, "%Y-%m-%d")
    except ValueError:
        raise ValueError(
            "Format de data invàlid. Utilitza YYYY-MM-DD."
        ) from None
    if data.strftime("%Y-%m-%d") != data_limit:
        raise ValueError("Format de data invàlid. Utilitza YYYY-MM-DD.")


def afegir_tasca(titol, assignatura, data_limit=None):
    tasques = carregar_tasques()
    if not titol and not assignatura:
        raise ValueError("El títol i l'assignatura són obligatoris.")
    if not titol:
        raise ValueError("El títol és obligatori.")
    if not assignatura:
        raise ValueError("L'assignatura és obligatòria.")
    validar_data_limit(data_limit)
    nou_id = max((tasca["id"] for tasca in tasques), default=0) + 1
    tasca = Task(nou_id, titol, assignatura, data_limit=data_limit)
    tasques.append(tasca.to_dict())
    desar_tasques(tasques)
    return tasca


def llistar_tasques():
    return [Task.from_dict(dades) for dades in carregar_tasques()]


def main():
    parser = argparse.ArgumentParser(
        description="Eina CLI per gestionar tasques acadèmiques."
    )
    subordres = parser.add_subparsers(dest="ordre", required=True)

    afegir = subordres.add_parser("add", help="Crea una nova tasca")
    afegir.add_argument("--title", required=True, help="Títol de la tasca")
    afegir.add_argument(
        "--subject", required=True, help="Assignatura de la tasca"
    )
    afegir.add_argument(
        "--due", help="Data límit de la tasca (YYYY-MM-DD)", default=None
    )

    subordres.add_parser("list", help="Mostra totes les tasques registrades")

    args = parser.parse_args()

    if args.ordre == "add":
        try:
            tasca = afegir_tasca(args.title, args.subject, args.due)
        except ValueError as error:
            print(f"Error: {error}")
        else:
            print(f"Tasca [ID: {tasca.id}] creada amb èxit")
    else:
        tasques = llistar_tasques()
        if not tasques:
            print("Registre de tasques buit.")
        else:
            for tasca in tasques:
                print(tasca)


if __name__ == "__main__":
    main()
