# TODO Напишите функцию find_common_participants


def find_common_participants(first_list, second_list, separator=','):
  first_list = first_list.split(separator)
  second_list = second_list.split(separator)


  general = []


  for name_1 in first_list:
    for name_2 in second_list:
      if name_1 == name_2:
        general.append(name_1)


  return list(set(general))




participants_first_group = "Иванов|Петров|Сидоров"
participants_second_group = "Петров|Сидоров|Смирнов"


print(find_common_participants(participants_first_group, participants_second_group, separator='|'))










