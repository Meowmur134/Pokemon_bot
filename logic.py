from random import randint
import requests


class Pokemon:
    pokemons = {}

    # Инициализация объекта (конструктор)
    def __init__(self, pokemon_trainer):

        self.pokemon_trainer = pokemon_trainer

        self.pokemon_number = randint(1, 1000)
        self.img = self.get_img()
        self.name = self.get_name()
        self.shiny_img = self.get_shiny_img()
        self.level = self.get_level()

        Pokemon.pokemons[pokemon_trainer] = self

    # Метод для получения картинки покемона через API
    def get_img(self):
        url = f'https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}'
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return (data['sprites']["other"]["home"]["front_default"])
        else:
            return "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcT5Eh0rFW04quLr4JBvSl5XdZKPEXRWqPi1rGG-jHskArWBrdN0unjDjD6GWKIyhdjVHwndv64Qk5oVoETA5rKBZWHgy_ssvC1DgHKbWQ&s=10"

    # Метод для получения имени покемона через API
    def get_name(self):
        url = f'https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}'
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return (data['forms'][0]['name'])
        else:
            return "Pikachu"

    def get_shiny_img(self):
        url = f'https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}'
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return (data['sprites']["other"]["home"]["front_shiny"])
        else:
            return "https://assetsio.gnwcdn.com/Pokemon_Shiny_Pikachu.jpg?width=2048&height=2048&fit=bounds&quality=85&format=jpg&auto=webp"

    def get_level(self):
        return (int(randint(1, 21)))

    # Метод класса для получения информации
    def info(self):
        return f"Имя твоего покеомона: {self.name}"

    # Метод класса для получения картинки покемона
    def show_img(self):
        return self.img

    # Метод класса для получения блестящей картинки покемона
    def show_shiny_img(self):
        return self.shiny_img

    # Метод класса для получения случайного уровня покемона
    def show_level(self):
        return f"Уровень твоего покемона: {self.level}"
