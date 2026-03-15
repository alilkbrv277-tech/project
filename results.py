from database2 import create_tables
from validation import add_info
from isci_repositery import check_name, check_salary, check_dep
from statistics import sort_salary_desc

create_tables()

name = input("İşçi adı daxil edin: ")
salary = int(input("Maaşı daxil edin: "))
dep = int(input("Department id daxil edin: "))

if check_name(name) and check_salary(salary) and check_dep(dep):
    add_info(name, salary, dep)
    print("Məlumat əlavə edildi")
else:
    print("Validation xətası")

print("Maaşa görə sıralama:")

sort_salary_desc()

if __name__ == "__main__":
    create_tables()