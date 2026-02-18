# Parallel Arrays

Often times what we want to do with data is associate data together.  So far we have looked arrays/lists to create data under one umbrella or characteristic

For example a list of groceries, scores, names, etc...

But what happens if you want to basically associate multiple items together that may be in separate lists or arrays.

For example you have a list of names and a list of bank account balances.  Maybe I want to associate the balances with the names of the individuals that own the account

Enter the parallel array / list

# How It Works
Parallel arrays work by making sure that two lists or arrays are related by putting the related data at the same index.  For example if we look below and wanted to associate Zach with a bank balance of 100.00 it would look this

```
names = ["Zach","Tim","James"]
balances = [100.00,200.00,1000.00]
```
Basically, this would allow me to loop or call the related data by the same position or index, which would allow me to keep the data related. 

Donside of this is that you could possible get things out of order or misplaced if you add or delete data in the arrays without being careful


