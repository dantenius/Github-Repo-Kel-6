from baggage import validate_baggage

def test_checked_bisnis_overweight_harus_gagal():
    # Aturan bisnis: Maksimal 40kg. Jadi kalau bawa 41kg harusnya False (Gagal)
    assert validate_baggage(41, "checked", "business", "domestic", False, True) == False