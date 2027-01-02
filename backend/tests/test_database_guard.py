import pytest

from tests.database_guard import find_database_problem


def test_separate_test_database_is_allowed():
    assert find_database_problem("summitquest_test", "summitquest") is None


@pytest.mark.parametrize(
    ("test_name", "app_name"),
    [
        ("summitquest", "summitquest"),
        ("summitquest", "other"),
        ("same_test", "same_test"),
        ("summitquest_test", ""),
        ("", "summitquest"),
    ],
)
def test_unsafe_database_is_refused(test_name, app_name):
    assert find_database_problem(test_name, app_name) is not None
