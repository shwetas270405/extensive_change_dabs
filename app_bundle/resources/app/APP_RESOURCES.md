# resources/app — the app

| File | What it declares |
| --- | --- |
| `webapp.app.yml` | The Databricks App that serves your web app: its name (namespaced per developer in dev), its source folder (`../../src/app`), and its attachment to the Lakebase database declared in `../lakebase/`. |

This folder declares exactly one resource — the app — which is why it holds a
single file (unlike `../lakebase/`, which declares six). The app's Postgres
attachment is a block *inside* the app resource, not a separate resource.

File names follow Databricks' mandated `<key>.<resource-type>.yml` convention.
The `.app.yml` suffix is required — `webapp` is the part we chose, and it does
not repeat the suffix.