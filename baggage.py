def validate_baggage(baggage_weight, baggage_type, passenger_class, flight_type, hazardous_item, passport_valid):
    if hazardous_item:
        return False
    if flight_type == "international" and not passport_valid:
        return False
    if baggage_type == "carry-on" and baggage_weight > 7:
        return False
    if baggage_type == "checked" and passenger_class == "economy" and baggage_weight > 30:
        return False

     # Aturan bisnis: Kelas bisnis mendapatkan tambahan jatah bagasi sebesar 10 kg
    limit_bagasi = 30
    if passenger_class == "business":
        limit_bagasi += 10

    if baggage_type == "checked" and baggage_weight > limit_bagasi:
        return False

    return True # selesai orang 1 dan orang 2