"""
actions/database_agent.py
Universal Database Interaction Tool for PostgreSQL, MySQL, SQLite, MongoDB.
Implements Section 29 of the TRISHA Specification.
"""
from typing import Dict, Any, List
import subprocess
import os

def database_agent(parameters: dict = None, player=None) -> str:
    """Safe database inspection, export, and querying tool."""
    params = parameters or {}
    db_type = params.get("db_type", "sqlite").lower()
    action = params.get("action", "")
    connection = params.get("connection", "")

    if not action:
        return "Error: Database action required (query, schema, list_tables, export)."

    if db_type == "sqlite":
        # Connection parameter is expected to be a file path
        if not os.path.isfile(connection):
            return f"Error: SQLite database file not found at {connection}"
        try:
            import sqlite3
            conn = sqlite3.connect(connection)
            cursor = conn.cursor()

            if action == "list_tables":
                cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
                tables = cursor.fetchall()
                if not tables:
                    return f"No tables found in {connection}."
                lines = [f"### Tables in SQLite DB: {os.path.basename(connection)}"]
                for t in tables:
                    lines.append(f"- {t[0]}")
                return "\n".join(lines)

