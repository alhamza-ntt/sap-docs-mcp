import nox

nox.options.default_venv_backend = "uv"


@nox.session(python=["3.11", "3.12", "3.13"])
def tests(session: nox.Session) -> None:
    """Run the test suite using pytest across multiple Python versions.

    Args:
        session (nox.Session): The Nox session object.

    """
    session.install(".")
    session.install("pytest")
    session.run("pytest")


@nox.session
def lint(session: nox.Session) -> None:
    """Lint the codebase using ruff.

    Args:
        session (nox.Session): The Nox session object.

    """
    session.install("ruff")
    session.run("ruff", "check", ".")
