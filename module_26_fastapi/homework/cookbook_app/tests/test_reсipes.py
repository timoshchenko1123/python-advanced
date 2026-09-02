import pytest 
import random


RECIPE = {
    "title": "Борщ",
    "cooking_time": 60,
    "ingredients": "свекла, капуста",
    "description": "варить долго",
}

@pytest.fixture()
def add_recipe(client):
    """создание ресурса"""

    response = client.post("/recipes", json=RECIPE)
    assert response.status_code == 201
    return response.json()


def test_recipe_list_empty(client):
    """проверка пустого списка рецептов"""

    response = client.get("/recipes")
    data = response.json()
    assert response.status_code == 200
    assert data == [], "список до добавления рецептов не пустой" 


def test_create_recipe(client):
    """проверка на создание рецепта"""

    response = client.post("/recipes", json=RECIPE)
    data = response.json()
    assert response.status_code == 201


def test_the_recipe_list_after_adding_a_recipe(client, add_recipe):
    """проверка списка рецептов после добавления рецепта"""

    response = client.get("/recipes")
    data = response.json()
    assert response.status_code == 200
    assert data, "список после добавления рецептов пустой"


def test_recept_data_after_adding(client, add_recipe):
    """проверка рецепта после добавления: поля, инкремент"""

    response = client.get(f"/recipes/{add_recipe["id"]}")
    data = response.json()    
    assert response.status_code == 200
    for key in ["title", "cooking_time", "ingredients", "description"]:
        assert data[key] == RECIPE[key], "неверные данные рецепта при создании"
    assert data["number_of_views"] == 1, "нет инкремента просмотров рецепта при запросе"


def test_for_non_existing_resource(client, add_recipe):
    """проверка на не существующий рецепт"""

    response = client.get("/recipes/999")
    assert response.status_code == 404, "нет ошибки для не существующего ресурса"


def test_creating_a_recipe_with_incorrect_data(client):
    """проверка валидации: cоздание рецепта с неверными данными"""

    for key in ["title", "cooking_time", "ingredients", "description"]:
        recipe_data = RECIPE.copy()
        recipe_data[key] = None
        response = client.post("/recipes", json=recipe_data)
        assert response.status_code == 422, "валидация не работает"


def test_creating_a_resource_with_a_new_name(client, add_recipe):
    """проверка бизнес логики: создание ресурса с повторным названием"""

    response = client.post("/recipes", json=RECIPE)
    assert response.status_code == 409, "нет ошибки 409 conflict"


def test_recipes_sort_by_number_of_views(client):
    """проверка бизнес логики: сортировка списка рецептов по популярности, 
    в случае равенства - по времени готовки"""

    recipes_spec = [
        {"title": "борщ", "cooking_time": 60, "views": 3},
        {"title": "салат", "cooking_time": 30, "views": 5},
        {"title": "каша", "cooking_time": 7, "views": 5},
        {"title": "яичница", "cooking_time": 13, "views": 1},
        {"title": "йогурт", "cooking_time": 1, "views": 2},
    ]

    for spec in recipes_spec:
        recipe_data = {**RECIPE, "title": spec["title"], "cooking_time": spec["cooking_time"]}
        response = client.post("/recipes", json=recipe_data)
        assert response.status_code == 201, "ошибка при создании рецепта"
        recipe_id = response.json()["id"]

        for _ in range(spec["views"]):
            detail = client.get(f"/recipes/{recipe_id}")
            assert detail.status_code == 200

    response = client.get("/recipes")
    assert response.status_code == 200, "ошибка при получении списка рецептов"

    all_recipes = response.json()
    assert len(all_recipes) == len(recipes_spec)

    titles = [recipe["title"] for recipe in all_recipes]
    assert titles == ["каша", "салат", "борщ", "йогурт", "яичница"], "неправильная сортировка"
    
    for prev, curr in zip(all_recipes, all_recipes[1:]):
        if prev["number_of_views"] == curr["number_of_views"]:
            assert prev["cooking_time"] <= curr["cooking_time"]
        else:
            assert prev["number_of_views"] > curr["number_of_views"]