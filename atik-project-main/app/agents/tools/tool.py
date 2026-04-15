from langchain_core.tools import tool
from typing import List, Dict, Any
import pandas as pd
import os

# Resolve directory where this file lives
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))

# 🔥 FIX: point to storage/documents
DOCUMENTS_DIR = os.path.join(CURRENT_DIR, "storage", "documents")

# Mapping of allowed Excel files
EXCEL_FILES = {
  #  2: "ab2d0c95-905c-4d37-b9a5-615e150c261c_NDVP_51071.xlsx",
    3: "NDVP_51071 (1).xlsx",
  # 4: "16110009.docx",
   # 5: "e1d2bd36-1e8f-45ef-8323-d827c3438521_NDVP_51071.xlsx",
   # 6: "e97fb2e8-3e0e-451c-b065-14e34d9a6cee_NDVP_23456.xlsx",
}

@tool(
    description=(
        "Reads a predefined Excel test-case document from disk using an integer "
        "identifier (2–6) and returns all rows as structured JSON objects. "
        "Allowed values for excel_number are: 2, 3, 4, 5, 6."
    )
)
async def get_info(excel_number: int) -> List[Dict[str, Any]]:
    """
    Load a configured Excel file and return its contents as structured records.
    """

    if excel_number not in EXCEL_FILES:
        return [{
            "error": "Invalid excel_number. Allowed values are: 2, 3, 4, 5, 6"
        }]

    file_name = EXCEL_FILES[excel_number]
    file_path = os.path.join(DOCUMENTS_DIR, file_name)

    # Debug logging
    print(f"[get_info] Loading Excel file: {file_path}")

    if not os.path.exists(file_path):
        return [{
            "error": f"File not found at path: {file_path}"
        }]

    try:
        df = pd.read_excel(file_path).fillna("")
        
        return df.to_dict(orient="records")
    except Exception as e:
        return [{
            "error": f"Failed to read Excel file: {str(e)}"
        }]
