from dataclasses import dataclass, field
from typing import Any, Literal


@dataclass(frozen=True)
class TableInfo:
    name: str
    columns: list[str]
    rows: list[list[Any]]
    n_rows: int


@dataclass(frozen=True)
class TableRowsInfo:
    columns: list[str]
    rows: list[tuple[Any, ...]] = field(default_factory=list)


ColumnKind = Literal["core", "added"]


@dataclass(frozen=True)
class TableColumnInfo:
    name: str
    type: str
    kind: ColumnKind
