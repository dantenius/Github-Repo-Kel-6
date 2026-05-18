from baggage import validate_baggage

def test_checked_ekonomi_overweight_harus_gagal():
    assert validate_baggage(
        35,
        "checked",
        "economy",
        "domestic",
        False,
        True
    ) == False

def test_checked_ekonomi_pas_30kg_harus_lolos():
    assert validate_baggage(
        30,
        "checked",
        "economy",
        "domestic",
        False,
        True
    ) == True