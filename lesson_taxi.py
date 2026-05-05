from decimal import Decimal as D

class Ride:

    def __init__(self, delivery_cost, distance_cost, time_cost):
        """
        Тарифы:
            delivery_cost - стоимость подачи
            distance_cost - стоимость 1 км
            time_cost - стоимость 1 минуты
        """
        #
        # Инициализация атрибутов
        #

        # Тарифы
        self._delivery_cost = D(0)
        self._distance_cost = D(0)
        self._time_cost = D(0)

        # Параметры поездки
        self._distance = D(0)
        self._time = D(0)

        #
        # Заполнение атрибутов данными
        #
        self.set_delivery_cost(delivery_cost)
        self.set_distance_cost(distance_cost)
        self.set_time_cost(time_cost)

    #
    # Геттеры и сеттеры
    #
    def get_distance(self):
        return Ride.round(self._distance)

    def set_distance(self, distance):
        self._distance = D(distance)

    def get_time(self):
        return Ride.round(self._time)

    def set_time(self, time):
        self._time = D(time)

    def get_delivery_cost(self):
        return self._delivery_cost

    def set_delivery_cost(self, delivery_cost):
        delivery_cost = Ride._validate_cost(delivery_cost)
        self._delivery_cost = delivery_cost

    def get_distance_cost(self):
        return self._distance_cost

    def set_distance_cost(self, distance_cost):
        distance_cost = Ride._validate_cost(distance_cost)
        self._distance_cost = distance_cost

    def get_time_cost(self):
        return self._time_cost

    def set_time_cost(self, time_cost):
        time_cost = Ride._validate_cost(time_cost)
        self._time_cost = time_cost

    #
    # Вспомогательные методы
    #

    @staticmethod
    def _validate_cost(value):
        value = D(value)

        # Проверка минимального значения
        if value < 0:
            raise ValueError("Стоимость не может быть отрицательным числом")

        # Проверка максимального значения
        if value >= 1_000_000:
            raise ValueError("Стоимость не может быть более 999999")

        return value

    @staticmethod
    def round(value):
        return value.quantize(D("0.00"))

    def get_ride_cost(self):
        # Стоимость поездки без учета подачи

        # Вычисления
        ride_cost = self._distance_cost * self._distance + self._time_cost * self._time

        # Округление и возврат
        return Ride.round(ride_cost)

    def get_full_cost(self):
        # Полная стоимость поездки

        # Вычисления
        full_cost = self.get_ride_cost() + self._delivery_cost

        # Округление и возврат
        return Ride.round(full_cost)


class TaxiRide(Ride):

    def __init__(self, delivery_cost, distance_cost, time_cost):
        super().__init__(delivery_cost, distance_cost, time_cost)

        # Водитель и рейтинг
        self.driver = None
        self._rating = None

    def get_rating(self):
        return self._rating

    def set_rating(self, rating):
        self._rating = rating

    def set_driver(self, driver):
        self.driver = driver


class Person:

    def __init__(self, last_name, first_name):
        # Создаем атрибуты
        self._last_name = ""
        self._first_name = ""

        # Устанавливаем атрибуты
        self.set_last_name(last_name)
        self.set_first_name(first_name)

    # Геттеры и сеттеры
    def get_last_name(self):
        return self._last_name

    def set_last_name(self, last_name):
        self._last_name = last_name.strip()

    def get_first_name(self):
        return self._first_name

    def set_first_name(self, first_name):
        self._first_name = first_name.strip()

class Driver(Person):

    def __init__(self, id, last_name, first_name):
        super().__init__(last_name, first_name)
        self.id = id
        self._rides = []  # Поездки

    def get_rating(self):
        ratings = []

        # Перебираем все оценки
        for ride in self._rides:
            ride_rating = ride.get_rating()
            if ride_rating is not None:
                ratings.append(ride_rating)

        # Если оценок нет, то None
        if not ratings:
            return None

        rating = sum(ratings) / len(ratings)
        return round(rating, 2)

    def add_ride(self, ride):
        self._rides.append(ride)


    def get_earn(self):
        total = D("0")
        for ride in self._rides:
            total += Ride.get_full_cost(ride)
        income = total * D(0.8)
        return TaxiRide.round(D(income))


