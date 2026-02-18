#search and modify a parallel array
#this is a product inventory application
#we will have a list of produce ids, names, prices, and quantity(stock)

product_ids = ["P001","P002","P003"]
product_names = ["Laptop","Mouse","Keyboard"]
product_prices = [1200.00,22.99,15.00]
product_stock = [10,50,20]

search_id = input("Please enter the product ID you wish to lookup ")

#we will use a loop and break statement to keep going until you are done with purchases
while True:

    if search_id in product_ids:
        #grab the index of the product id
        index = product_ids.index(search_id)
        #now that we have the index, we can begin to modify or look up items based on that index
        print("Your products name is",product_names[index])
        buying_qty = int(input("Please enter the amount of this item you wish to buy "))
        product_stock[index] = product_stock[index] - buying_qty
        print("Your new stock is", product_stock[index])
        break
    else:
        print("Product not found")
        search_id = input("Please enter the product ID again to find a match ")

print("Here is a list of updated names, prices, and stock")

for i in range(len(product_ids)):
    print(product_names[i],product_prices[i],product_stock[i])
