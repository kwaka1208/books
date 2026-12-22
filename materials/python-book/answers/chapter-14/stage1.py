import lunch

lunch.show_menu()
price = lunch.prices["curry"]
print(f"curry: {lunch.points(price)} points")
price = lunch.prices["soup"]
print(f"soup: {lunch.points(price)} points")
