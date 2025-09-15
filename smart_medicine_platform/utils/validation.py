from datetime import datetime

class ExpiredMedicineError(Exception):
    pass

def is_valid_medicine(expiry_date):
    today = datetime.today()
    expiry = datetime.strptime(expiry_date, "%Y-%m-%d")
    if expiry < today:
        raise ExpiredMedicineError("This medicine is expired!")
    return True
