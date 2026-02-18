#search through parallel arrays and changing
#this is a product inventory application
#we will have a list of ids, names, prices, and quantity(stock)

product_ids = ["P001", "P002", "P003"]
product_names = ["Laptop", "Mouse", "Keyboard"]
product_prices = [1200.00,22.99,15.00]
product_stock = [10,50,20]
search_id = input("Please enter the product ID you wish to lookup ")

#This is how you can search through something without using the index directly
while True:
    if search_id in product_ids:
        #grab the index of what resulted in the search
        index = product_ids.index(search_id)
        menu_choice = input("Type in display to display product details,buy to buy it,exit to exit ")
        if menu_choice == "display":
            print(product_ids[index],product_names[index],product_prices[index],product_stock[index])
        #we can then modify the values that are associated with that index
        if menu_choice == "buy":
            print("Your product's name is", product_names[index])
            buying_qty = int(input("Please enter the amount of this item you wish to buy "))
            product_stock[index] = product_stock[index] - buying_qty
            print("Your new stock is", product_stock[index])
        if menu_choice == "exit":
            break      
    else:
        print("Product not found")
        search_id = input("Please enter the product ID again to find a match ")

print("Here is a list of updated products, prices, and qty based on your transaction")
for i in range(len(product_ids)):
    print(product_ids[i],product_names[i],product_prices[i],product_stock[i])