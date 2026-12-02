import argparse
import json
import os
from datetime import date, datetime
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


def editar_tasca(id_tasca, titol=None, assignatura=None, data_limit=None):
    tasques = [Task.from_dict(dades) for dades in carregar_tasques()]
    tasca = next((t for t in tasques if t.id == id_tasca), None)
    if tasca is None:
        raise ValueError(
            f"No s'ha trobat cap tasca amb ID {id_tasca}."
        )
    if titol is not None:
        if not titol:
            raise ValueError("El títol és obligatori.")
        tasca.titol = titol
    if assignatura is not None:
        if not assignatura:
            raise ValueError("L'assignatura és obligatòria.")
        tasca.assignatura = assignatura
    if data_limit is not None:
        validar_data_limit(data_limit)
        tasca.data_limit = data_limit
    desar_tasques([t.to_dict() for t in tasques])
    return tasca


def completar_tasca(id_tasca):
    tasques = [Task.from_dict(dades) for dades in carregar_tasques()]
    tasca = next((t for t in tasques if t.id == id_tasca), None)
    if tasca is None:
        raise ValueError(
            f"No s'ha trobat cap tasca amb ID {id_tasca}."
        )
    tasca.estat = "completada"
    desar_tasques([t.to_dict() for t in tasques])
    return tasca


def data_actual():
    valor = os.environ.get("TASKS_APP_AVUI")
    if valor:
        return datetime.strptime(valor, "%Y-%m-%d").date()
    return date.today()


def es_pendent(tasca):
    return tasca.estat == Task.ESTAT_PENDENT


def es_caducada(tasca, avui):
    if not es_pendent(tasca) or tasca.data_limit is None:
        return False
    data_limit = datetime.strptime(tasca.data_limit, "%Y-%m-%d").date()
    return data_limit < avui


def es_urgent(tasca, avui):
    if not es_pendent(tasca) or tasca.data_limit is None:
        return False
    data_limit = datetime.strptime(tasca.data_limit, "%Y-%m-%d").date()
    return 0 <= (data_limit - avui).days < 7


def formatar_tasca(tasca, avui):
    linia = str(tasca)
    if tasca.data_limit is not None:
        linia += f" (data límit: {tasca.data_limit})"
        if es_caducada(tasca, avui):
            linia += " [CADUCADA]"
        elif es_urgent(tasca, avui):
            linia += " [URGENT]"
    return linia


def calcular_resum(tasques, avui):
    return {
        "total": len(tasques),
        "pendents": sum(1 for tasca in tasques if es_pendent(tasca)),
        "completades": sum(
            1 for tasca in tasques if tasca.estat == "completada"
        ),
        "caducades": sum(
            1 for tasca in tasques if es_caducada(tasca, avui)
        ),
        "urgents": sum(1 for tasca in tasques if es_urgent(tasca, avui)),
    }


def mostrar_resum(tasques, avui):
    resum = calcular_resum(tasques, avui)
    print("Resum de tasques:")
    print(f"- Total: {resum['total']}")
    print(f"- Pendents: {resum['pendents']}")
    print(f"- Completades: {resum['completades']}")
    print(f"- Caducades: {resum['caducades']}")
    print(f"- Urgents: {resum['urgents']}")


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

    editar = subordres.add_parser("edit", help="Modifica una tasca existent")
    editar.add_argument("--id", type=int, required=True, help="ID de la tasca")
    editar.add_argument("--title", default=None, help="Nou títol de la tasca")
    editar.add_argument(
        "--subject", default=None, help="Nova assignatura de la tasca"
    )
    editar.add_argument(
        "--due", default=None, help="Nova data límit (YYYY-MM-DD)"
    )

    completar = subordres.add_parser(
        "complete", help="Marca una tasca com a completada"
    )
    completar.add_argument(
        "--id", type=int, required=True, help="ID de la tasca"
    )

    llistar = subordres.add_parser(
        "list", help="Mostra totes les tasques registrades"
    )
    llistar.add_argument(
        "--summary",
        action="store_true",
        help="Mostra el resum estadístic de les tasques",
    )
    llistar.add_argument(
        "--subject",
        default=None,
        help="Filtra les tasques per assignatura",
    )
    llistar.add_argument(
        "--keyword",
        default=None,
        help="Filtra les tasques per paraula clau al títol",
    )

    args = parser.parse_args()

    if args.ordre == "add":
        try:
            tasca = afegir_tasca(args.title, args.subject, args.due)
        except ValueError as error:
            print(f"Error: {error}")
        else:
            print(f"Tasca [ID: {tasca.id}] creada amb èxit")
    elif args.ordre == "edit":
        try:
            tasca = editar_tasca(
                args.id, args.title, args.subject, args.due
            )
        except ValueError as error:
            print(f"Error: {error}")
        else:
            print(f"Tasca [ID: {tasca.id}] actualitzada amb èxit")
    elif args.ordre == "complete":
        try:
            tasca = completar_tasca(args.id)
        except ValueError as error:
            print(f"Error: {error}")
        else:
            print(f"Tasca [ID: {tasca.id}] marcada com a completada")
    else:
        tasques = llistar_tasques()
        avui = data_actual()
        if args.subject:
            tasques = [
                tasca
                for tasca in tasques
                if tasca.assignatura.lower() == args.subject.lower()
            ]
        if args.keyword:
            tasques = [
                tasca
                for tasca in tasques
                if args.keyword.lower() in tasca.titol.lower()
            ]
        if args.summary:
            mostrar_resum(tasques, avui)
        elif not tasques:
            if args.subject or args.keyword:
                print(
                    "No s'han trobat tasques amb els criteris indicats."
                )
            else:
                print("Registre de tasques buit.")
        else:
            for tasca in tasques:
                print(formatar_tasca(tasca, avui))


if __name__ == "__main__":
    main()
