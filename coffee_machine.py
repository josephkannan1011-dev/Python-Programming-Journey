from menu import Menu
resource = {
    "water" : 300,
    "milk" : 400,
    "coffee" : 100
}
money = 0

off = False
while not off:
    order = input("What would you like to have ?(latte/espresso/cappuccino):")
    if order == "off":
        break
    if order == "report":
        for ingredient in resource:
            print(f"{ingredient}: {resource[ingredient]}")
        print(f"Money:{money}")
        continue  
    for ingredient in Menu[order]["ingredients"]:
        if resource[ingredient] < Menu[order]["ingredients"][ingredient]:
            print(f"Sorry we don't have enough {ingredient}")       
            break
    else:
        print("Please insert coin")
        five_rupee = int(input("How many 5Rs. coin:"))
        ten_rupee = int(input("How many 10Rs. coin:"))
        twenty_rupee = int(input("How many 20Rs. coin:"))
        total = 5 * five_rupee + 10 * ten_rupee + 20 * twenty_rupee 
        cofee_cost = Menu[order]["cost"]
        if total >= cofee_cost:
            change = total - cofee_cost
            print(f"Here is your change:{change}")   
            print(f"Enjoy your {order}") 
            money += Menu[order]["cost"]
            for ingredient in Menu[order]["ingredients"]:
                resource[ingredient] -= Menu[order]["ingredients"][ingredient] 
        elif total < cofee_cost:
            print("Not enough money.Your money will be refunded")
























