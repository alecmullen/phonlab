from phonlab.db.base.table_info import TableColumnInfo, TableRowsInfo
from phonlab.project.model.project_table import TableColumn, TableRows


def to_table_rows(table_rows_info: TableRowsInfo) -> TableRows:
    return TableRows(table_rows_info.columns, table_rows_info.rows)


def to_table_column(table_column_info: TableColumnInfo) -> TableColumn:
    return TableColumn(
        table_column_info.name, table_column_info.type, table_column_info.kind
    )
