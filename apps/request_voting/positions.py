# Preserve the numeric links and stored position names used by existing ballots.
POSITIONS = (
    "Computer science rep",
    "commerece rep",
    "MCJ",
    "economics rep",
    "management rep",
    "english rep",
    "first year ug rep",
    "second year ug rep",
    "third year ug rep",
    "first year pg rep",
    "second year pg rep",
    "finearts",
    "join secretary",
    "general caption",
    "magazine editor",
    "UUC",
    "general secretary",
    "vice chairman",
    "chairman",
)
DEPARTMENTS = ("Computer Science", "Commerce", "Mass Communication And Journalism",
               "Economics", "Management", "English")
YEARS = ("UG 1st Year", "UG 2nd Year", "UG 3rd Year", "PG 1st Year", "PG 2nd Year")


def eligible_positions(student):
    department = student.departmentl.strip().casefold()
    if department == "mcj":
        department = DEPARTMENTS[2].casefold()
    year = student.year.strip().casefold()
    return {
        index: position for index, position in enumerate(POSITIONS)
        if index >= 11
        or (index < 6 and department == DEPARTMENTS[index].casefold())
        or (6 <= index < 11 and year == YEARS[index-6].casefold())
    }
