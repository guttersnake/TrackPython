# TODO Напишите функцию для поиска индекса товара


def search_engine(goods, good_type):
  if good_type not in goods:
    return None
  return goods.index(good_type)




items_list = ['яблоко', 'банан', 'апельсин', 'груша', 'киви', 'банан']




for find_item in ['банан', 'груша', 'персик']:
   index_item = search_engine(items_list, find_item)  # TODO Вызовите функцию, что получить индекс товара
   if index_item is not None:
       print(f"Первое вхождение товара '{find_item}' имеет индекс {index_item}.")
   else:
       print(f"Товар '{find_item}' не найден в списке.")