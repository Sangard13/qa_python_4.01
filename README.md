# qa_python
Тесты для BooksCollector

test_add_new_book_various_cases - добавление книг с разными названиями (валидные/невалидные)
test_add_duplicate_book_not_added - защита от дубликатов при добавлении книг
test_set_book_genre_various_cases - установка разных жанров (валидные/невалидные)
test_set_genre_to_nonexistent_book - установка жанра несуществующей книге
test_get_book_genre_book_with_genre - получение жанра книги с установленным жанром
test_get_book_genre_book_without_genre - получение жанра книги без жанра
test_get_book_genre_nonexistent_book - получение жанра несуществующей книги
test_get_books_with_specific_genre - фильтрация книг по определенному жанру
test_get_books_for_children - отбор детских книг (исключая возрастные жанры)
test_add_book_in_favorites_valid_books - добавление валидных книг в избранное
test_add_book_in_favorites_duplicate_not_added - защита от дубликатов в избранном
test_add_book_in_favorites_nonexistent_book_not_added - добавление несуществующей книги в избранное
test_delete_from_favorites - удаление книги из избранного
test_get_favorites_list - получение списка избранных книг
test_get_books_genre - получение всего словаря книг с жанрами
test_comprehensive_workflow - комплексная проверка всего рабочего процесса