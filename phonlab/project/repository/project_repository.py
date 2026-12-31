from typing import Any, Protocol

from ..model.metadata import MetadataColumn, MetadataTarget
from ..model.project_table import TableColumn, TableRows
from ..model.recording import Recording, RecordingUpsertResult
from ..model.table_data import TableData


class ProjectRepository(Protocol):
    """Reads what the project database holds, for analysis. Nothing is changed."""

    def schema_version(self) -> int:
        """The version of the schema the database was made with"""
        ...

    def list_tables(self) -> list[str]: ...

    def table_columns(self, table: str) -> list[TableColumn]:
        """Raises ValueError if the database has no such table"""
        ...

    def read_rows(self, table: str) -> TableRows:
        """Every row of a table, with all its columns, in the order they were
        added. Raises ValueError if the database has no such table"""
        ...

    def recording_talkers(self) -> TableRows:
        """`recording` (file stem) and `talker` (name), a row for each talker of
        each recording, in the order they were recorded"""
        ...

    def tiers(self) -> TableRows:
        """`recording`, `tier`, `talker` and `n_labels`, a row for each tier of
        each recording"""
        ...

    def labels(
        self,
        tiers: list[str] | None = None,
        recordings: list[str] | None = None,
        talkers: list[str] | None = None,
    ) -> TableRows:
        """`recording`, `tier`, `talker`, `t1`, `t2` and `label`, a row for each
        label, limited to the tiers, recordings and talkers given"""
        ...

    def close(self) -> None: ...
    def upsert_recordings(
        self, recordings: list[Recording], remove_others: bool = True
    ) -> RecordingUpsertResult:
        """Record the recordings next to their annotations, adding the ones that are
        new. With remove_others, rows for recordings not given that hold no
        annotation content are deleted"""
        ...

    def list_recordings(self) -> list[Recording]: ...
    def list_talkers(self) -> list[str]: ...
    def builtin_columns(self, target: MetadataTarget) -> list[str]: ...
    def add_metadata(
        self,
        target: MetadataTarget,
        columns: list[MetadataColumn],
        values: dict[str, dict[str, Any]],
    ) -> int: ...
    def read_metadata(self, target: MetadataTarget) -> dict[str, dict[str, Any]]: ...
    def replace_words(
        self, columns: list[MetadataColumn], rows: list[tuple[str, dict[str, Any]]]
    ) -> int:
        """Makes the word table of the database, with a row for each word and the
        columns given (word -> column -> value), replacing any it has. Returns how many
        rows were written."""
        ...

    def read_table(self, name: str, limit: int) -> TableData: ...
