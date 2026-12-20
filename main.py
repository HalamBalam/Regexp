from pprint import pprint
# читаем адресную книгу в формате CSV в список contacts_list
import csv
import re

def find_contact(fio, result_indices, result_list):
  if fio in result_indices:
    return result_indices[fio]

  if len(fio) == 3:
    fi = (fio[0], fio[1])
    if fi in result_indices:
      contact = result_list[result_indices[fi]]
      if not contact[2] or contact[2] == fio[2]:
        return result_indices[fi]

  return None


def format_phone_number(phone_number):
  phone_pattern = r"^(\+7|8)?\s*\(?(\d{3})\)?\s*[-\s]?(\d{3})[-\s]?(\d{2})[-\s]?(\d{2})"
  replacement_pattern = r"+7(\2)\3-\4-\5"
  result = re.sub(phone_pattern, replacement_pattern, phone_number)

  phone_pattern = r"\(?доб\D*(\d+)\)?"
  replacement_pattern = r"доб.\1"

  return re.sub(phone_pattern, replacement_pattern, result)


with open("phonebook_raw.csv", encoding="utf-8") as f:
  rows = csv.reader(f, delimiter=",")
  contacts_list = list(rows)
#pprint(contacts_list)

result_indices = {}
result_list = contacts_list[0:1]

for contact in contacts_list[1:]:
  fio = " ".join(contact[:3]).split()
  fio = [p for p in fio if p]  # убираем пустые строки
  fio += ["", "", ""]  # дополняем до 3 элементов

  if fio[2]:
    contact_key = (fio[0], fio[1], fio[2])
  else:
    contact_key = (fio[0], fio[1])

  contact_index = find_contact(contact_key, result_indices, result_list)

  if contact_index:
    result_contact = result_list[contact_index]
  else:
    result_indices[contact_key] = len(result_list)
    if len(contact_key) == 3:
      result_indices[(fio[0], fio[1])] = len(result_list)

    result_contact = ['' for _ in range(len(contact))]
    result_contact[0], result_contact[1] = fio[0], fio[1]

  result_contact[2] = fio[2] if fio[2] else result_contact[2]
  result_contact[3] = contact[3] if contact[3] else result_contact[3]
  result_contact[4] = contact[4] if contact[4] else result_contact[4]

  result_phone = format_phone_number(contact[5])

  result_contact[5] = result_phone if result_phone else result_contact[5]
  result_contact[6] = contact[6] if contact[6] else result_contact[6]

  if not contact_index:
    result_list.append(result_contact)


# код для записи файла в формате CSV
with open("phonebook.csv", "w", encoding="utf-8") as f:
  datawriter = csv.writer(f, delimiter=',', lineterminator='\n')
  # Вместо contacts_list подставьте свой список
  datawriter.writerows(result_list)