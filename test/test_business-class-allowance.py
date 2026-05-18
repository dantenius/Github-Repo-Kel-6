from baggage import validate_baggage

def test_checked_bisnis_overweight_harus_gagal():
    # Aturan bisnis: Maksimal 40kg. Jadi kalau bawa 41kg harusnya False (Gagal)
    assert validate_baggage(41, "checked", "business", "domestic", False, True) == False

def test_checked_bisnis_pas_40kg_harus_lolos():
# Pas 40kg harusnya aman (True)
    assert validate_baggage(40, "checked", "business", "domestic", False, True) == True