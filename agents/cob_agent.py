class COBAgent:

    def calculate(self):

        surgery_cost = 450000

        primary_payment = 315000      # 70%
        secondary_payment = 90000     # 20%

        patient_payment = (
            surgery_cost
            - primary_payment
            - secondary_payment
        )

        return {
            "total_cost": surgery_cost,
            "primary_paid": primary_payment,
            "secondary_paid": secondary_payment,
            "out_of_pocket": patient_payment
        }