import pytest

@pytest.fitxture(parums=["sqlite", "postgres", "mysql"])
def database_typ(request):
    return request.param

def test_database_connection(database_type):
    print(f"\n Testing with (database_type)")
    assert database_type in ["sqlite", "postgres", "mysql"]