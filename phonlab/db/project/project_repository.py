from phonlab.db.project.project_mapping import to_table_column, to_table_rows

from ...project.model.project_table import TableColumn, TableRows
from ...project.repository.project_repository import ProjectRepository
from .project_datasource import ProjectDataSource


class DataProjectRepository(ProjectRepository):
    def __init__(self, local_datasource: ProjectDataSource):
        self.local_datasource = local_datasource

    def schema_version(self) -> int:
        return self.local_datasource.schema_version()

    def list_tables(self) -> list[str]:
        return self.local_datasource.list_tables()

    def table_columns(self, table: str) -> list[TableColumn]:
        columns = self.local_datasource.table_columns(table)
        return [to_table_column(column) for column in columns]

    def read_rows(self, table: str) -> TableRows:
        rows = self.local_datasource.read_rows(table)
        return to_table_rows(rows)

    def recording_talkers(self) -> TableRows:
        rows = self.local_datasource.recording_talkers()
        return to_table_rows(rows)

    def tiers(self) -> TableRows:
        rows = self.local_datasource.tiers()
        return to_table_rows(rows)

    def labels(
        self,
        tiers: list[str] | None = None,
        recordings: list[str] | None = None,
        talkers: list[str] | None = None,
    ) -> TableRows:
        rows = self.local_datasource.labels(tiers, recordings, talkers)
        return to_table_rows(rows)

    def close(self) -> None:
        self.local_datasource.database.close()
