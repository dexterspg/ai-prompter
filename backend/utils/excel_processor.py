import pandas as pd
from typing import Dict, List, Any
import json


class ExcelProcessor:
    """Utility class for processing Excel files"""

    @staticmethod
    def read_excel(file_path: str) -> Dict[str, Any]:
        """
        Read Excel file and return structured data

        Args:
            file_path: Path to the Excel file

        Returns:
            Dictionary containing sheets data and metadata
        """
        try:
            # Read all sheets
            excel_file = pd.ExcelFile(file_path)

            result = {
                "sheets": {},
                "sheet_names": excel_file.sheet_names,
                "metadata": {
                    "total_sheets": len(excel_file.sheet_names)
                }
            }

            for sheet_name in excel_file.sheet_names:
                df = pd.read_excel(file_path, sheet_name=sheet_name)

                # Convert DataFrame to dict with better handling of data types
                sheet_data = {
                    "columns": df.columns.tolist(),
                    "data": json.loads(df.to_json(orient='records', date_format='iso')),
                    "shape": {
                        "rows": len(df),
                        "columns": len(df.columns)
                    },
                    "summary": ExcelProcessor._get_column_summary(df)
                }

                result["sheets"][sheet_name] = sheet_data

            return result

        except Exception as e:
            raise ValueError(f"Error reading Excel file: {str(e)}")

    @staticmethod
    def _get_column_summary(df: pd.DataFrame) -> Dict[str, Any]:
        """Generate summary statistics for each column"""
        summary = {}

        for column in df.columns:
            col_type = str(df[column].dtype)

            summary[column] = {
                "type": col_type,
                "non_null_count": int(df[column].count()),
                "null_count": int(df[column].isna().sum())
            }

            # Add statistics for numeric columns
            if pd.api.types.is_numeric_dtype(df[column]):
                summary[column].update({
                    "min": float(df[column].min()) if not pd.isna(df[column].min()) else None,
                    "max": float(df[column].max()) if not pd.isna(df[column].max()) else None,
                    "mean": float(df[column].mean()) if not pd.isna(df[column].mean()) else None,
                })

        return summary

    @staticmethod
    def dataframe_to_context_string(df: pd.DataFrame, max_rows: int = 100) -> str:
        """
        Convert DataFrame to a string representation for AI context

        Args:
            df: pandas DataFrame
            max_rows: Maximum number of rows to include

        Returns:
            String representation of the data
        """
        # Limit rows if necessary
        df_limited = df.head(max_rows)

        context = f"DataFrame with {len(df)} rows and {len(df.columns)} columns\n\n"
        context += f"Columns: {', '.join(df.columns.tolist())}\n\n"
        context += "Sample data:\n"
        context += df_limited.to_string(index=False)

        if len(df) > max_rows:
            context += f"\n\n(Showing first {max_rows} of {len(df)} rows)"

        return context
