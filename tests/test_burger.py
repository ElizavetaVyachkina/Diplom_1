import pytest

from unittest.mock import Mock
from praktikum.burger import Burger

class TestBurger:
# тест на контруктор создания пустой булочки
    def test_constructor_creates_empty_burger():
        burger = Burger()

        assert burger.bun is None
        assert burger.ingredients == []

# тест установка булочки
    def test_set_buns_sets_bun(burger):
        mock_bun = Mock()
        burger.set_buns(mock_bun)
        assert burger.bun == mock_bun

    # тест повторной установки булочки
    def test_set_buns_replaces_previous_bun(burger):
        first_bun = Mock()
        second_bun = Mock()
        burger.set_buns(first_bun)
        burger.set_buns(second_bun)
        assert burger.bun == second_bun

    # тест на добавление 1 ингредиента

    def test_add_ingredient_adds_ingredient_to_list(burger):
        mock_ingredient = Mock()
        burger.add_ingredient(mock_ingredient)

        assert mock_ingredient in burger.ingredients
        assert len(burger.ingredients) == 1

    # тест на добавление нескольких ингредиентов
    def test_add_ingredient_adds_multiple_ingredients(burger):
        mock_ingredient1 = Mock()
        mock_ingredient2 = Mock()

        burger.add_ingredient(mock_ingredient1)
        burger.add_ingredient(mock_ingredient2)

        assert burger.ingredients == [mock_ingredient1, mock_ingredient2]

    # тест на удаление ингредиента по индексу
    def test_remove_ingredient_removes_correct_ingredient(burger):
        mock_ingredient1 = Mock()
        mock_ingredient2 = Mock()

        burger.add_ingredient(mock_ingredient1)
        burger.add_ingredient(mock_ingredient2)

        burger.remove_ingredient(0)

        assert burger.ingredients == [mock_ingredient2]

    # тест на перемещение игредиентов местами
    def test_move_ingredient_changes_order(burger):
        ingredient1 = Mock(name="ingredient1")
        ingredient2 = Mock(name="ingredient2")
        ingredient3 = Mock(name="ingredient3")

        burger.add_ingredient(ingredient1)
        burger.add_ingredient(ingredient2)
        burger.add_ingredient(ingredient3)

        burger.move_ingredient(0, 2)

        assert burger.ingredients == [
            ingredient2,
            ingredient3,
            ingredient1,
        ]

    
    # тест стоимости бургера
    @pytest.mark.parametrize(
        "bun_price, ingredient_prices, expected_price",
        [
            (100, [], 200),
            (100, [50], 250),
            (100, [50, 25], 275),
            (200, [100, 200, 300], 1000),
        ],
    )
    def test_get_price_returns_correct_price(
        burger,
        bun_price,
        ingredient_prices,
        expected_price,
    ):
        bun = Mock()
        bun.get_price.return_value = bun_price

        burger.bun = bun

        ingredients = []
        for price in ingredient_prices:
            ingredient = Mock()
            ingredient.get_price.return_value = price
            ingredients.append(ingredient)

        burger.ingredients = ingredients

        assert burger.get_price() == expected_price


    #тест возврата чека

    def test_get_receipt_returns_correct_receipt(burger):
        bun = Mock()
        bun.get_name.return_value = "black bun"
        bun.get_price.return_value = 100
        
        sauce = Mock()
        sauce.get_name.return_value = "spicy"
        sauce.get_type.return_value = "SAUCE"
        sauce.get_price.return_value = 100

        filling = Mock()
        filling.get_name.return_value = "cheese"
        filling.get_type.return_value = "FILLING"
        filling.get_price.return_value = 200

        burger.bun = bun
        burger.ingredients = [sauce, filling]
        expected = (
            "(==== black bun ====)\n"
            "= sauce spicy =\n"
            "= filling cheese =\n"
            "(==== black bun ====)\n\n"
            "Price: 500"
        )
        assert burger.get_receipt() == expected

        