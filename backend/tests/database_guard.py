def find_database_problem(test_name: str, app_name: str) -> str | None:
    """Explain why the tests must not run, or return None if it is safe.

    The tests delete and recreate their database, so they must never use
    the application database.
    """
    if not app_name:
        return "POSTGRES_APP_DB is not set."
    if not test_name.endswith("_test"):
        return "The name of the test database must end with _test."
    if test_name == app_name:
        return "The test database and the application database are the same."
    return None
