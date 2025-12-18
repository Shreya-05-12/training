book={
    'title':'movie',
    'author':'me',
    'year':2024
}
book['price']=300
book['year']=2025
del book['price']
for key in book:
    print(key,'>',book[key])