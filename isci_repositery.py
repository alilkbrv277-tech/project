def check_name(isci_ad):
    if isci_ad is None or isci_ad.strip() == "":
        print("Ad boş ola bilməz")
        return False
    return True

def check_salary(isci_maas):
    if isci_maas <= 100:
        print("Maaş 100-dən böyük olmalıdır")
        return False
    return True

def check_dep(dep_id):
    if dep_id >= 0:
        return True
    else:
        return False