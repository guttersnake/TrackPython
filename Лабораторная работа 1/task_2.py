# TODO Найдите количество книг, которое можно разместить на дискете
amount_bytes = 1.44 * 1024 * 1024

one_book = 4*25*50*100

total = amount_bytes // one_book

print("Количество книг, помещающихся на дискету:", int(total))
