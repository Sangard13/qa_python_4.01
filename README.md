# qa_python
Тесты для BooksCollector

test_add_new_book_various_cases - проверяет добавление книг с разными названиями (валидные/невалидные)
test_add_duplicate_book_not_added - проверяет, что дубликаты не добавляются
test_set_book_genre_various_cases - проверяет установку разных жанров (валидные/невалидные)
test_set_genre_to_nonexistent_book - проверяет установку жанра несуществующей книге
test_get_book_genre_functionality - проверяет получение жанра книги (с жанром/без/несуществующая)
test_get_books_with_specific_genre - проверяет фильтрацию книг по жанру
test_get_books_for_children - проверяет отбор детских книг (без возрастного рейтинга)
test_add_to_favorites - проверяет добавление в избранное (дубликаты/несуществующие)
test_delete_from_favorites - проверяет удаление из избранного
test_get_favorites_list - проверяет получение списка избранного
test_get_books_genre - проверяет получение всего словаря книг
test_comprehensive_workflow - проверяет полный цикл работы приложения