import sqlite3
import tkinter as tk
from tkinter import messagebox

con = sqlite3.connect('books.db')
cur = con.cursor()

query_1 = """
    CREATE TABLE IF NOT EXISTS Authors (
        id BIGINT PRIMARY KEY,
        First_Name VARCHAR(50) NOT NULL,
        Last_Name VARCHAR(50) NOT NULL,
        Birth_Year INT,
        Death_Year INT,
        Bio TEXT
    );
"""

query_2 = """
    CREATE TABLE IF NOT EXISTS Books (
        id BIGINT PRIMARY KEY,
        Title VARCHAR(255) NOT NULL,
        Published_date INT,
        Author_id BIGINT,
        FOREIGN KEY (Author_id) REFERENCES Authors(id)
    );
"""

cur.execute(query_1)
cur.execute(query_2)

authors_data = [
    (1, "Лев", "Толстой", 1828, 1910, "Русский писатель, заставлял свою жену семь раз вручную переписывать Войну и Мир."),
    (2, "Джордж", "Оруэлл", 1903, 1950, "Британский писатель и публицист, автор антиутопий."),
    (3, "Джоан", "Роулинг", 1965, None, "Британская писательница, автор серии книг о Гарри Поттере."),
    (4, "Фёдор", "Достоевский", 1821, 1881, "Русский писатель, мыслитель, философ и публицист, экзальтик."),
    (5, "Эрнест", "Хэмингуэй", 1899, 1961, "Американский писатель, журналист, лауреат Нобелевской премии.")
]
books_data = [
    (1, "Война и мир", 1869, 1),
    (2, "Анна Каренина", 1878, 1),
    (3, "1984", 1949, 2),
    (4, "Скотный двор", 1945, 2),
    (5, "Гарри Поттер и философский камень", 1997, 3),
    (6, "Гарри Поттер и Тайная комната", 1998, 3),
    (7, "Преступление и наказание", 1866, 4),
    (8, "Идиот", 1868, 4),
    (9, "Старик и море", 1952, 5),
    (10, "Прощай, оружие!", 1929, 5)
]

cur.executemany(
    "INSERT OR IGNORE INTO Authors VALUES (?, ?, ?, ?, ?, ?);",
    authors_data)
cur.executemany(
    "INSERT OR IGNORE INTO Books VALUES (?, ?, ?, ?);",
    books_data)
con.commit()
con.close()

def show_books():
    con = sqlite3.connect('books.db')
    cur = con.cursor()
    cur.execute("SELECT * FROM Books;")
    print("\n--- Список книг ---")
    for row in cur.fetchall():
        print(f"ID: {row[0]} | Название: {row[1]} | Год: {row[2]} | ID Автора: {row[3]}")
    con.close()

def show_authors():
    con = sqlite3.connect('books.db')
    cur = con.cursor()
    cur.execute("SELECT * FROM Authors;")
    print("\n--- Список авторов ---")
    for row in cur.fetchall():
        print(f"ID: {row[0]} | {row[1]} {row[2]} | Годы жизни: {row[3]}-{row[4]} | Биографическая справка: {row[5]}")
    con.close()

def add_book():
    con = sqlite3.connect('books.db')
    cur = con.cursor()
    print("\n--- Добавление новой книги ---")
    try:
        book_id = int(input("Введите id книги (число): "))
        title = input("Введите название книги: ")
        pub_date = input("Введите год публикации (или нажмите 'Enter', если неизвестно): ")
        published_date = int(pub_date) if pub_date.strip() else None
        author_id = int(input("Введите ID автора: "))

        cur.execute("""
            INSERT INTO Books (id, Title, Published_date, Author_id) 
            VALUES (?, ?, ?, ?);
        """, (book_id, title, published_date, author_id))
        con.commit()
        print("Книга добавлена")
    except ValueError:
        print("ID, год и ID автора должны быть числами.")
    except sqlite3.IntegrityError as e:
        print(f"Проверьте, чтобы в таблице {e} не было автора и книги с такими ID")
    finally:
        con.close()

def add_author():
    con = sqlite3.connect('books.db')
    cur = con.cursor()
    print("\n--- Добавление нового автора ---")
    
    a_id = int(input("Введите id автора (число): "))
    first_name = input("Введите имя (без фамилии): ")
    last_name = input("Введите фамилию: ")
    
    birth = input("Введите год рождения (или нажмите 'Enter', если неизвестно): ")
    birth_year = int(birth) if birth.strip() else None
    
    death = input("Введите год смерти (или нажмите 'Enter', если жив или неизвестно): ")
    death_year = int(death) if death.strip() else None
    
    bio = input("Введите биографическую справку: ")

    cur.execute("""
        INSERT INTO Authors (id, First_Name, Last_Name, Birth_Year, Death_Year, Bio) 
        VALUES (?, ?, ?, ?, ?, ?);
    """, (a_id, first_name, last_name, birth_year, death_year, bio))
    
    con.commit()
    print("Автор добавлен")
    con.close()


def interface():
    def save_book():
        b_id = entry_id.get()
        title = entry_title.get()
        pub_date = entry_date.get()

        if not b_id or not title:
            messagebox.showerror("Заполните обязательные поля id и Title")
            return

        con = sqlite3.connect('books.db')
        cur = con.cursor()
        
        cur.execute("""
            INSERT INTO Books (id, Title, Published_date) 
            VALUES (?, ?, ?);
        """, (int(b_id), title, int(pub_date) if pub_date else None))
        
        con.commit()
        con.close()
        
        messagebox.showinfo(f"Книга '{title}' добавлена")
        entry_id.delete(0, tk.END)
        entry_title.delete(0, tk.END)
        entry_date.delete(0, tk.END)

    root = tk.Tk()
    root.title("Добавление книги в БД")
    root.geometry("350x200") 

    tk.Label(root, text="ID книги:").grid(row=0, column=0, padx=10, pady=5, sticky="e")
    entry_id = tk.Entry(root)
    entry_id.grid(row=0, column=1, padx=10, pady=5)

    tk.Label(root, text="Название (Title):").grid(row=1, column=0, padx=10, pady=5, sticky="e")
    entry_title = tk.Entry(root)
    entry_title.grid(row=1, column=1, padx=10, pady=5)

    tk.Label(root, text="Год публикации:").grid(row=2, column=0, padx=10, pady=5, sticky="e")
    entry_date = tk.Entry(root)
    entry_date.grid(row=2, column=1, padx=10, pady=5)

    btn_add = tk.Button(root, text="Add (Добавить)", command=save_book, bg="lightgreen")
    btn_add.grid(row=3, column=0, columnspan=2, pady=20, ipadx=50)

    root.mainloop()

def main():
    con = sqlite3.connect('books.db')
    cur = con.cursor()
    while True:
        print("\nМеню программы:")
        print("1) Отобразить данные об авторах;")
        print("2) Отобразить данные о книгах;")
        print("3) Добавить нового автора;")
        print("4) Добавить новую книгу;")
        print("5) Открыть окно добавления книги;")
        print("0) Выход.")
        
        choice = input("Введите соответствующее число (0-5): ")

        if choice == '1':
            show_authors()
        elif choice == '2':
            show_books()
        elif choice == '3':
            add_author()
        elif choice == '4':
            add_book()
        elif choice == '5':
            interface()
        elif choice == '0':
            print("Выход из программы")
            break
        else:
            print("Введено неверное значение")

if __name__ == "__main__":
    main()