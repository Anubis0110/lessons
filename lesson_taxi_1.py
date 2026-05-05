class Taxi:

    def __init__(self, delivery_cost, distance_cost, time_cost):
        """
        Тарифы:
            delivery_cost - стоимость подачи
            distance_cost - стоимость 1 км
            time_cost - стоимость 1 минуты
        Путь:
            distance - расстояние в км
            time - время в минутах
        """
        self.delivery_cost = delivery_cost  # стоимость подачи
        self.distance_cost = distance_cost
        self.time_cost = time_cost

    def get_ride_cost(self, distance=0, time=0):
        # Стоимость поездки без учета подачи
        return round(self.distance_cost * distance + self.time_cost * time, 2)

    def get_full_cost(self, distance=0, time=0):
        # Полная стоимость поездки
        return round(self.get_ride_cost(distance, time) + self.delivery_cost, 2)

    def set_delivery_cost(self, delivery_cost):
        self.delivery_cost = delivery_cost

    def set_distance_cost(self, distance_cost):
        self.distance_cost = distance_cost

    def set_time_cost(self, time_cost):
        self.time_cost = time_cost




taxi = Taxi(133, 8.4, 18.9)

# Первичные показатели
print(taxi.get_ride_cost())
#0
print(taxi.get_full_cost())
#133

# Стоимость поездки (передаем дистанцию и время в минутах)
print(taxi.get_ride_cost(14.1, 13.5))
#373.59

# Полная стоимость поездки (передаем дистанцию и время в минутах)
print(taxi.get_full_cost(14.1, 13.5))
#506.59