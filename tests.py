import pytest
from main import BooksCollector


class TestBooksCollector:

    @pytest.fixture
    def collector(self):
        return BooksCollector()

    @pytest.mark.parametrize('book_name, expected_result', [
        ('Стеклянный трон', True),
        ('A' * 40, True),
        ('', False),
        ('A' * 41, False),
    ])
    def test_add_new_book_various_cases(self, collector, book_name, expected_result):
        """Тестирование добавления книг с различными названиями"""
        collector.add_new_book(book_name)
        if expected_result:
            assert book_name in collector.books_genre
        else:
            assert book_name not in collector.books_genre

    def test_add_duplicate_book_not_added(self, collector):
        """Тестирование, что дубликаты книг не добавляются"""
        collector.add_new_book('Тень ветра')
        collector.add_new_book('Тень ветра')
        assert len(collector.books_genre) == 1

    @pytest.mark.parametrize('genre, expected_success', [
        ('Фантастика', True),
        ('Ужасы', True),
        ('Несуществующий', False),
    ])
    def test_set_book_genre_various_cases(self, collector, genre, expected_success):
        """Тестирование установки различных жанров"""
        collector.add_new_book('Песнь кинжала')
        collector.set_book_genre('Песнь кинжала', genre)
        if expected_success:
            assert collector.books_genre['Песнь кинжала'] == genre
        else:
            assert collector.books_genre['Песнь кинжала'] == ''

    def test_set_genre_to_nonexistent_book(self, collector):
        """Тестирование установки жанра для несуществующей книги"""
        collector.set_book_genre('Исчезнувшая комната', 'Фантастика')
        assert 'Исчезнувшая комната' not in collector.books_genre

    def test_get_book_genre_book_with_genre(self, collector):
        """Тестирование метода get_book_genre для книги с установленным жанром"""
        collector.add_new_book('Ночной цирк')
        collector.set_book_genre('Ночной цирк', 'Фантастика')

        assert collector.get_book_genre('Ночной цирк') == 'Фантастика'

    def test_get_book_genre_book_without_genre(self, collector):
        """Тестирование метода get_book_genre для книги без жанра"""
        collector.add_new_book('Соляной путь')

        assert collector.get_book_genre('Соляной путь') == ''

    def test_get_book_genre_nonexistent_book(self, collector):
        """Тестирование метода get_book_genre для несуществующей книги"""
        assert collector.get_book_genre('Невидимый город') is None

    def test_get_books_with_specific_genre(self, collector):
        """Тестирование получения книг по определенному жанру"""
        collector.add_new_book('Стальное сердце')
        collector.add_new_book('Огненная душа')
        collector.add_new_book('Шепот теней')

        collector.set_book_genre('Стальное сердце', 'Фантастика')
        collector.set_book_genre('Огненная душа', 'Фантастика')
        collector.set_book_genre('Шепот теней', 'Детективы')

        fantasy_books = collector.get_books_with_specific_genre('Фантастика')
        assert len(fantasy_books) == 2
        assert 'Стальное сердце' in fantasy_books
        assert 'Огненная душа' in fantasy_books

    def test_get_books_for_children(self, collector):
        """Тестирование фильтрации детских книг - исключаются жанры с возрастным рейтингом ('Ужасы', 'Детективы')"""
        collector.add_new_book('Лунный жемчуг')
        collector.add_new_book('Кричащий дом')
        collector.add_new_book('Радужные сны')

        collector.set_book_genre('Лунный жемчуг', 'Мультфильмы')
        collector.set_book_genre('Кричащий дом', 'Ужасы')
        collector.set_book_genre('Радужные сны', 'Фантастика')

        children_books = collector.get_books_for_children()
        assert 'Лунный жемчуг' in children_books
        assert 'Радужные сны' in children_books
        assert 'Кричащий дом' not in children_books

    def test_add_book_in_favorites_valid_books(self, collector):
        """Тестирование метода add_book_in_favorites с валидными книгами"""
        collector.add_new_book('Звездная пыль')
        collector.add_new_book('Осколки времени')

        collector.add_book_in_favorites('Звездная пыль')
        collector.add_book_in_favorites('Осколки времени')

        assert len(collector.favorites) == 2
        assert 'Звездная пыль' in collector.favorites
        assert 'Осколки времени' in collector.favorites

    def test_add_book_in_favorites_duplicate_not_added(self, collector):
        """Тестирование метода add_book_in_favorites - дубликаты не добавляются"""
        collector.add_new_book('Звездная пыль')

        collector.add_book_in_favorites('Звездная пыль')
        collector.add_book_in_favorites('Звездная пыль')  # Дубликат

        assert len(collector.favorites) == 1
        assert collector.favorites.count('Звездная пыль') == 1

    def test_add_book_in_favorites_nonexistent_book_not_added(self, collector):
        """Тестирование метода add_book_in_favorites - несуществующая книга не добавляется"""
        collector.add_book_in_favorites('Забытая мелодия')  # Несуществующая

        assert 'Забытая мелодия' not in collector.favorites
        assert len(collector.favorites) == 0

    def test_delete_from_favorites(self, collector):
        """Тестирование удаления книг из избранного"""
        collector.add_new_book('Хрустальный ключ')
        collector.add_new_book('Бумажные города')

        collector.add_book_in_favorites('Хрустальный ключ')
        collector.add_book_in_favorites('Бумажные города')

        collector.delete_book_from_favorites('Хрустальный ключ')
        assert 'Хрустальный ключ' not in collector.favorites
        assert 'Бумажные города' in collector.favorites

    def test_get_favorites_list(self, collector):
        """Тестирование получения списка избранных книг"""
        collector.add_new_book('Тихий океан')
        collector.add_new_book('Алый след')
        collector.add_new_book('Золотой компас')

        collector.add_book_in_favorites('Тихий океан')
        collector.add_book_in_favorites('Алый след')

        favorites = collector.get_list_of_favorites_books()
        assert len(favorites) == 2
        assert 'Тихий океан' in favorites
        assert 'Алый след' in favorites
        assert 'Золотой компас' not in favorites

    def test_get_books_genre(self, collector):
        """Тестирование получения всего словаря книг"""
        collector.add_new_book('Морской бриз')
        collector.add_new_book('Город призраков')
        collector.set_book_genre('Морской бриз', 'Фантастика')

        books_genre = collector.get_books_genre()
        expected = {'Морской бриз': 'Фантастика', 'Город призраков': ''}
        assert books_genre == expected

    def test_comprehensive_workflow(self, collector):
        """Комплексный тест полного workflow приложения"""
        collector.add_new_book('Темный лес')
        collector.add_new_book('Серебряный ветер')
        collector.add_new_book('Смех сквозь слезы')

        collector.set_book_genre('Темный лес', 'Ужасы')
        collector.set_book_genre('Серебряный ветер', 'Фантастика')
        collector.set_book_genre('Смех сквозь слезы', 'Комедии')

        collector.add_book_in_favorites('Серебряный ветер')
        collector.add_book_in_favorites('Смех сквозь слезы')

        assert collector.get_book_genre('Темный лес') == 'Ужасы'
        assert len(collector.get_books_with_specific_genre('Фантастика')) == 1
        assert 'Смех сквозь слезы' in collector.get_books_for_children()
        assert len(collector.get_list_of_favorites_books()) == 2