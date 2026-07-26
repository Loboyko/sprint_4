import pytest
from main import BooksCollector

class TestBooksCollector:

    def test_add_new_book_add_two_books(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')
        assert len(collector.get_books_genre()) == 2

    def test_set_book_genre_detektiv(self):
        collector = BooksCollector()
        new_name = 'Гордость и предубеждение и зомби'
        collector.add_new_book(new_name)
        genre_test=collector.genre[2]
        collector.set_book_genre(new_name, genre_test)
        assert collector.get_book_genre(new_name) == genre_test

    def test_set_book_genre_wrong_genre(self):
        collector = BooksCollector()
        new_name = 'Гордость и предубеждение и зомби'
        collector.add_new_book(new_name)
        genre_test='белиберда'
        collector.set_book_genre(new_name, genre_test)
        assert collector.get_book_genre(new_name)==""
        
    def test_get_book_genre_not_none(self):
        collector = BooksCollector()
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.set_book_genre('Гордость и предубеждение и зомби', 'Фантастика')
        assert collector.get_book_genre('Гордость и предубеждение и зомби')=='Фантастика'

    def test_get_books_with_specific_genre_horrors(self):
        collector = BooksCollector()
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.set_book_genre('Гордость и предубеждение и зомби', 'Ужасы')
        list_horrors=collector.get_books_with_specific_genre('Ужасы')
        assert 'Гордость и предубеждение и зомби' in list_horrors
        
    def test_get_books_genre_comedy(self):
        collector = BooksCollector()
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.set_book_genre('Гордость и предубеждение и зомби', 'Комедии')
        list_comedy=collector.get_books_with_specific_genre('Комедии')
        assert 'Гордость и предубеждение и зомби' in list_comedy
    
    def test_get_books_for_children_only(self):
        collector = BooksCollector()
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.set_book_genre('Гордость и предубеждение и зомби', 'Комедии')
        collector.add_new_book('Гордость против зомби')
        collector.set_book_genre('Гордость против зомби', 'Ужасы')
        list_comedy=collector.get_books_with_specific_genre('Комедии')
        list_horrors=collector.get_books_with_specific_genre('Ужасы')
        assert 'Гордость и предубеждение и зомби' in list_comedy and 'Гордость против зомби' in list_horrors

    def test_get_books_for_children_returns_book_with_allowed_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.set_book_genre('Гордость и предубеждение и зомби', 'Комедии')
        list_for_children=collector.get_books_for_children()
        assert 'Гордость и предубеждение и зомби' in list_for_children

    def test_get_books_for_children_excludes_age_restricted_genres(self):
        collector = BooksCollector()
        collector.add_new_book('Гордость против зомби')
        collector.set_book_genre('Гордость против зомби', 'Ужасы')
        list_for_children=collector.get_books_for_children()
        assert 'Гордость против зомби' not in list_for_children
    
    def test_add_book_in_favorites_added(self):
        collector = BooksCollector()
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_book_in_favorites('Гордость и предубеждение и зомби')
        assert 'Гордость и предубеждение и зомби' in collector.favorites

    def test_delete_book_from_favorites_removes_book(self):
        collector = BooksCollector()
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_book_in_favorites('Гордость и предубеждение и зомби')
        list_favorites=collector.favorites.copy()  # Сохраняем состояние до удаления
        collector.delete_book_from_favorites('Гордость и предубеждение и зомби')
        assert 'Гордость и предубеждение и зомби' not in collector.favorites
        assert list_favorites == collector.favorites

    def test_delete_book_from_favorites_copy_preserves_reference(self):
        collector = BooksCollector()
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_book_in_favorites('Гордость и предубеждение и зомби')
        list_favorites = collector.favorites
        collector.delete_book_from_favorites('Гордость и предубеждение и зомби')
        assert list_favorites == collector.favorites

    def test_get_list_of_favorites_books_not_null(self):
        collector = BooksCollector()
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_book_in_favorites('Гордость и предубеждение и зомби')
        assert len(collector.get_list_of_favorites_books())>0

    def test_get_list_of_favorites_books_contains_book(self):
            collector = BooksCollector()
            collector.add_new_book('Гордость и предубеждение и зомби')
            collector.add_book_in_favorites('Гордость и предубеждение и зомби')
            assert 'Гордость и предубеждение и зомби' in collector.get_list_of_favorites_books()

    @pytest.mark.parametrize('name_book, book_genre',[("Буратино", "Ужасы"),("Мимино","Комедии"),("Звездолет","Детективы")]) 
    def test_set_book_genre_tree_books(self, name_book, book_genre):
        collector = BooksCollector()
        collector.add_new_book(name_book)
        collector.set_book_genre(name_book, book_genre)
        assert collector.get_book_genre(name_book)==book_genre
