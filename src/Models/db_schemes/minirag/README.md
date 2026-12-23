# Run Alembic Migrations
## Configuration
$ cp alembic.ini.example alembic.ini
$ Update the alembic.ini with your database credentials (sqlalchemy.url)
$ (Optional) Create a new migration
$ alembic revision --autogenerate -m "Add ..."
## Upgrade the database
$ alembic upgrade head


$cd models/db_schemes/minirag/

$revision: Create a new migration.
$--autogenerate: Detect changes between SQLAlchemy models and the database.
$-m: Add a description for the migration.
$"Initial Commit": A descriptive name for the change.
$alembic revision --autogenerate - "Initial Commit
$Release your latest version.
$alembic upgrade head$