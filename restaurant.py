class Restaurant:
    def __init__(self, resaurant_name, cuisine_type):
        """Initialize restaurant name and cuisine type."""
        self.restuarant_name = resaurant_name
        self.cuisine_type = cuisine_type
        self.number_served = 10
    
    def describe_restaurant(self):
        print(f"The name of the restaurant is '{self.restuarant_name.title()}'.")
        print(f"They make {self.cuisine_type} in it.")
    
    def open_restaurant(self):
        print("The restaurant is open now.")
    
    def set_number_served(self, number_customers):
        """adds to the number of served foods"""
        self.number_served += number_customers

    def increment_number_served(self, number_customers):
        """adds to the served foods"""
        self.number_served += number_customers

class IceCreamStand(Restaurant):
    """it represents an icecream stand"""
    def __init__(self, restaurant_name, cuisine_type):
        """the same things that were in the restaurant class"""
        super().__init__(restaurant_name, cuisine_type)
        self.flavors = ['chocolate','vanilla','zaffron']

    def display_flavors(self):
        """it shows the flavors the icecream stand has"""
        print(self.flavors)

restaurant = Restaurant("Havij","fast food")
print(restaurant.restuarant_name)
print(restaurant.cuisine_type)
restaurant.describe_restaurant()
restaurant.open_restaurant()

restaurant1 = Restaurant('kariz','sandwich')
restaurant2 = Restaurant('kahoo','pizza')
restaurant3 = Restaurant('zoghal','burger')

restaurant1.describe_restaurant()
restaurant2.describe_restaurant()
restaurant3.describe_restaurant()

restaurant4 = Restaurant('haji','kabab')
restaurant4.describe_restaurant()

restaurant4.set_number_served(10)
print(restaurant4.number_served)

restaurant4.set_number_served(3)
print(restaurant4.number_served)
restaurant4.increment_number_served(5)
print(restaurant4.number_served)

icecream1 = IceCreamStand('yakh','icecream')
icecream1.describe_restaurant()
icecream1.display_flavors()