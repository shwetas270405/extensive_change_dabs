# resources/lakebase — the data plane

One subfolder per Lakebase instance, named for the instance. This template
ships the placeholder `my_lakebase/` — rename it (e.g. `ros_calc/`) when
instantiating. Each instance folder holds exactly the six files below; a
second instance (e.g. for CBR or another app) adds a sibling folder with the
same layout, so file names never collide. `../app/` stays a single file
because it declares exactly one resource — the app — while one Lakebase
instance is six.

In every instance folder, each file declares one resource, and no file
needs opening to know its job:

| File | What it declares |
| --- | --- |
| `lakebase_project.postgres_project.yml` | The Lakebase project — the top-level container everything else lives in. Also holds commented-out optional blocks (UC table sync, UC catalog binding). |
| `production_branch.postgres_branch.yml` | The protected `production` branch every project gets — declared so the bundle manages and protects it. |
| `primary_endpoint.postgres_endpoint.yml` | The `primary` read-write endpoint — the autoscaling compute that serves database connections. |
| `app_role.postgres_role.yml` | A dedicated Postgres role for the app, so app data is not owned by your personal user. |
| `people.postgres_role.yml` | Two OAuth Postgres roles for humans (deliberately one file, not one per role): `people` — members of the `${people_group}` Databricks group; `users` — members of `${users_group}` (default: all workspace users). |
| `app_database.postgres_database.yml` | The app's own database, owned by that role. |

File names follow Databricks' mandated `<key>.<resource-type>.yml` convention;
the key restates the object so each file reads as a plain description.