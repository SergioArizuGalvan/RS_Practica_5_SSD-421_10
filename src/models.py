import json


class Task:
    ESTAT_PENDENT = "pendent"

    def __init__(
        self,
        id,
        titol,
        assignatura,
        estat=ESTAT_PENDENT,
        data_limit: str | None = None,
    ):
        self.id = id
        self.titol = titol
        self.assignatura = assignatura
        self.estat = estat
        self.data_limit: str | None = data_limit

    def to_dict(self):
        dades = {
            "id": self.id,
            "titol": self.titol,
            "assignatura": self.assignatura,
            "estat": self.estat,
        }
        if self.data_limit is not None:
            dades["data_limit"] = self.data_limit
        return dades

    @classmethod
    def from_dict(cls, dades):
        return cls(
            dades["id"],
            dades.get("titol", dades.get("title")),
            dades.get("assignatura", dades.get("subject")),
            dades.get("estat", dades.get("status", cls.ESTAT_PENDENT)),
            dades.get("data_limit"),
        )

    def to_json(self):
        return json.dumps(self.to_dict(), ensure_ascii=False)

    @classmethod
    def from_json(cls, text):
        return cls.from_dict(json.loads(text))

    def __str__(self):
        return (
            f"[{self.id}] {self.titol} ({self.assignatura}) "
            f"- estat: {self.estat}"
        )
