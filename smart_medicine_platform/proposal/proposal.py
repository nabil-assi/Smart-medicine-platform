from models.medicine import Medicine
from utils.validation import is_valid_medicine, ExpiredMedicineError
from utils.plotting import plot_medicine_distribution

class ProjectProposal:
    def __init__(self):
        self.medicines = []

    def add_medicine(self, name, category, quantity, expiry_date):
        try:
            if is_valid_medicine(expiry_date):
                med = Medicine(name, category, quantity, expiry_date)
                self.medicines.append(med)
                print(f"✅ Medicine added: {med}")
        except ExpiredMedicineError as e:
            print(f"⚠️ {e}")

    def list_medicines(self):
        if not self.medicines:
            print("No medicines available.")
            return
        for med in self.medicines:
            print(med)

    def show_statistics(self):
        plot_medicine_distribution(self.medicines)
