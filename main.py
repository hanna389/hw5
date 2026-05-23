import re

file_path = r"C:\Users\admin\Downloads\A_Vinnytska_gazeta_Pustiva_Novi_dytsadky_tse_chudova_prykmeta_2015.txt"

with open(file_path, mode="r") as file:
    text = file.read()

ukr_words = re.findall(r"\b[А-ЯЮЄҐІЇа-яюєґєії\'’ʼ-]+[А-ЯЮЄҐІЇа-яюєґєії]\b", text)

all_words = re.findall(r"\w+", text)

numbers = re.findall(r"\b[0-9]+%?\b|\b[IVXLCDM]+\b", text)

print(f"Кількість слів літерами української мови: {len(ukr_words)}")
print(f"Кількість слів: {len(all_words)}")
print(f"Кількість числових значень: {len(numbers)}")