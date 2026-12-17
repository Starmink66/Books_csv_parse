
# задание 1 
def get_books(list):
    with open(list, 'r+') as file:
        content = file.read()
    return line_then_separator(content)
    
def file_line(file):
    new_file = file.strip().split('\n')
    return new_file

def file_separator(lines):
    return list(map(lambda line: line.split('|'), lines))

def compose(f, g):
    return lambda x: f(g(x))

line_then_separator = compose(file_separator, file_line)

print('Задание 1: ',get_books('books.csv'))

# задание 2
list_books = get_books('books.csv')

merge_author_title = lambda row: [row[0], f'{row[1]}, {row[2]}', row[3], row[4]]

merge_in_books = list(map(merge_author_title, list_books))

def filtered_books(listname, substr):
    return list(filter(lambda row: substr.lower() in row[1].lower(), listname))

print('Задание 2: ',filtered_books(merge_in_books, 'python'))

# задание 3

list_filtered = filtered_books(merge_in_books, 'python')

multiplication = lambda x, y: x*y

merge_quantity_price = list(map(lambda row: (row[0], int(row[2])*float(row[3])), list_filtered))

print('Задание 3: ', merge_quantity_price)