"""
app.py - minimal placeholder app.

Proves read connectivity to the attached Lakebase (PostgreSQL) database.
Replace this file with your real app — see APP_SOURCE_GUIDE.md in this folder for
the full connection pattern (token refresh, schema ownership, deploy order).

Connection model:
  - When a Lakebase resource is attached, Databricks injects
    PGHOST / PGPORT / PGDATABASE / PGUSER / PGSSLMODE into the app
    runtime, plus LAKEBASE_ENDPOINT (declared in app.yaml via
    valueFrom: postgres).
  - The database password is a short-lived OAuth token minted by the
    app's service principal via the Databricks SDK. No static
    credentials exist anywhere in this code.
"""

import os
from urllib.parse import quote

import streamlit as st
from databricks.sdk import WorkspaceClient
from sqlalchemy import create_engine, text


def get_engine():
    """Build a SQLAlchemy engine from the PG* variables Databricks injects,
    using a freshly minted token as the password."""
    host = os.environ["PGHOST"]
    port = os.environ.get("PGPORT", "5432")
    db = os.environ.get("PGDATABASE", "databricks_postgres")
    user = quote(os.environ["PGUSER"], safe="")
    w = WorkspaceClient()  # pre-authenticated in the app runtime
    token = quote(
        w.postgres.generate_database_credential(
            endpoint=os.environ["LAKEBASE_ENDPOINT"]
        ).token,
        safe="",
    )
    url = f"postgresql+psycopg2://{user}:{token}@{host}:{port}/{db}?sslmode=require"
    return create_engine(url)


st.set_page_config(page_title="My Lakebase App", page_icon="\U0001F4E6")
st.title("My Lakebase App - placeholder")

try:
    with get_engine().connect() as conn:
        version = conn.execute(text("SELECT version()")).scalar_one()
    st.success("Lakebase: connected")
    st.caption(version)
except Exception as exc:
    st.error(f"Could not connect to the Lakebase database:\n\n{exc}")
