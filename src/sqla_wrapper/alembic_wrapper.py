import shutil
import typing as t
from pathlib import Path

from alembic import autogenerate, util
from alembic.config import Config
from alembic.runtime.environment import EnvironmentContext
from alembic.script import Script, ScriptDirectory

from .cli import click_cli, proper_cli_cli
from .sqlalchemy_wrapper import SQLAlchemy


__all__ = ("Alembic",)

StrPath = t.Union[str, Path]
DEFAULT_FILE_TEMPLATE = "%%(year)d_%%(month).2d_%%(day).2d_%%(rev)s_%%(slug)s"
TEMPLATE_FILE = "script.py.mako"


class Alembic:
    """Provide an Alembic environment and migration API.

    For a more in-depth understanding of these methods and the extra options, you
    can read the
    [documentation for the Alembic config](https://alembic.sqlalchemy.org/en/latest/tutorial.html#editing-the-ini-file).

    Args:
        db: A `sqla_wrapper.SQLAlchemy` instance.
        path: Path to the migrations folder.
        **options: Other alembic options

    """

    def __init__(
        self,
        db: SQLAlchemy,
        path: StrPath = "db/migrations",
        **options,
    ) -> None:
        self.db = db
        self.path = path = Path(path).absolute()
        options["script_location"] = str(path)
        self.config = self._get_config(options)
        self.init(path)
        self.script_directory = ScriptDirectory.from_config(self.config)

    def revision(
        self, message: str, *, empty: bool = False, parent: str = "head"
    ) -> "Script | None":
        """Create a new revision.
        Auto-generate operations by comparing models and database.

        Args:
            message: Revision message.
            empty: Generate just an empty migration file, not the operations.
            parent: Parent revision of this new revision.

        """
        pass

    def upgrade(self, target: str = "head", *, sql: bool = False, **kwargs) -> None:
        """Run migrations to upgrade database.

        Args:
            target: Revision target or "from:to" range if `sql=True`.
                "head" by default.
            sql: Don't emit SQL to database, dump to standard output instead.
            kwargs: Optional arguments.

                If these are passed, they are sent directly
                to the `upgrade()` functions within each revision file.
                To use, modify the `script.py.mako`template file
                so that the `upgrade()` functions can accept arguments.

        """
        pass

    def downgrade(self, target: str = "-1", *, sql: bool = False, **kwargs) -> None:
        """Run migrations to downgrade database.

        Args:
            target: Revision target as an integer relative to the current
                state (e.g.: "-1"), or as a "from:to" range if `sql=True`.
                "-1" by default.
            sql: Don't emit SQL to database, dump to standard output instead.
            kwargs: Optional arguments.
                If these are passed, they are sent directly
                to the `downgrade()` functions within each revision file.
                To use, modify the `script.py.mako` template file
                so that the `downgrade()` functions can accept arguments.

        """
        pass

    def get_history(
        self, *, start: "str | None" = None, end: "str | None" = None
    ) -> list[Script]:
        """Get the list of revisions in chronological order.
        You can optionally specify the range of revisions to return.

        Args:
            start: From this revision (including it.)
            end: To this revision (including it.)

        """
        pass

    def history(
        self,
        *,
        verbose: bool = False,
        start: "str | None" = "base",
        end: "str | None" = "heads",
    ) -> None:
        """Print the list of revisions in chronological order.
        You can optionally specify the range of revisions to return.

        Args:
            verbose: If `True`, shows also the path and the docstring
                of each revision file.
            start: Optional starting revision (including it.)
            end: Optional end revision (including it.)

        """
        pass

    def stamp(
        self, target: str = "head", *, sql: bool = False, purge: bool = False
    ) -> None:
        """Set the given revision in the revision table. Don't run migrations.

        Args:
            target: The target revision; "head" by default.
            sql: Don't emit SQL to the database, dump to the standard output instead.
            purge: Delete all entries in the version table before stamping.

        """
        pass

    def _get_currents(self) -> "t.Tuple[Script | None, ...]":
        """Get the last revisions applied."""
        pass

    def get_current(self) -> "Script | None":
        """Get the last revision applied."""
        pass

    def current(self, verbose: bool = False) -> None:
        """Print the latest revision(s) applied.

        Args:
            verbose: If `True`, shows also the path and the docstring
                of the revision file.

        """
        pass

    def _get_heads(self) -> "t.Tuple[Script | None, ...]":
        """Get the list of the latest revisions."""
        pass

    def get_head(self) -> "Script | None":
        """Get the latest revision."""
        pass

    def head(self, verbose: bool = False) -> None:
        """Print the latest revision.

        Args:
            verbose: If `True`, shows also the path and the docstring
                of the revision file.

        """
        pass

    def init(self, path: StrPath) -> None:
        """Creates a new migration folder
        with a `script.py.mako` template file. It doesn't fail if the
        folder or file already exists.

        Args:
            path: Target folder.

        """
        pass

    def create_all(self) -> None:
        """Create all the tables from the current models
        and stamp the latest revision without running any migration.
        """
        pass

    def rev_id(self) -> str:
        """Generate a unique id for a revision.

        By default this uses `alembic.util.rev_id`. Override this
        method to change it.
        """
        pass

    def get_proper_cli(self) -> t.Any:
        pass

    def get_click_cli(self, name="db") -> t.Any:
        pass

    def get_flask_cli(self, name="db") -> t.Any:
        pass

    # Private

    def _get_config(self, options: dict[str, str]) -> Config:
        pass

    def _run_online(
        self, fn: t.Callable, *, kwargs: "dict | None" = None, **envargs
    ) -> None:
        """Emit the SQL to the database."""
        pass

    def _run_offline(
        self, fn: t.Callable, *, kwargs: "dict | None" = None, **envargs
    ) -> None:
        """Don't emit SQL to the database, dump to standard output instead."""
        pass
