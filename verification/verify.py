"""Run all finite mathematical and pulse checks."""
from verify_jets import check_basis_and_filters, check_formal_logs
from verify_pulses import check_equatorial, check_isotropic

if __name__ == "__main__":
    check_basis_and_filters()
    check_formal_logs()
    check_isotropic()
    check_equatorial()
    print("All finite checks passed.")
