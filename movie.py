import json
import os
from tkinter import *
from tkinter import ttk, messagebox

class MovieLibrary:
    def __init__(self, root):
        self.root = root
        self.root.title("Movie Library")
        self.root.geometry("800x500")
        
        self.movies = []
        self.data_file = "movies.json"
        
        self.load_data()
        self.create_widgets()
        self.update_table()
    
    def create_widgets(self):
        
        Label(self.root, text="Название:").grid(row=0, column=0, padx=5, pady=5)
        self.title_entry = Entry(self.root, width=25)
        self.title_entry.grid(row=0, column=1, padx=5, pady=5)
        
        Label(self.root, text="Жанр:").grid(row=0, column=2, padx=5, pady=5)
        self.genre_entry = Entry(self.root, width=15)
        self.genre_entry.grid(row=0, column=3, padx=5, pady=5)
        
        Label(self.root, text="Год:").grid(row=1, column=0, padx=5, pady=5)
        self.year_entry = Entry(self.root, width=10)
        self.year_entry.grid(row=1, column=1, padx=5, pady=5)
        
        Label(self.root, text="Рейтинг (0-10):").grid(row=1, column=2, padx=5, pady=5)
        self.rating_entry = Entry(self.root, width=10)
        self.rating_entry.grid(row=1, column=3, padx=5, pady=5)
        
       
        Button(self.root, text="Добавить фильм", command=self.add_movie, bg="lightgreen").grid(row=1, column=4, padx=10, pady=5)
        
      
        Label(self.root, text="Фильтр по жанру:").grid(row=2, column=0, padx=5, pady=10)
        self.filter_genre = Entry(self.root, width=15)
        self.filter_genre.grid(row=2, column=1, padx=5, pady=10)
        self.filter_genre.bind("<KeyRelease>", lambda e: self.update_table())
        
        Label(self.root, text="Фильтр по году:").grid(row=2, column=2, padx=5, pady=10)
        self.filter_year = Entry(self.root, width=10)
        self.filter_year.grid(row=2, column=3, padx=5, pady=10)
        self.filter_year.bind("<KeyRelease>", lambda e: self.update_table())
        
        Button(self.root, text="Сбросить", command=self.reset_filters).grid(row=2, column=4, padx=10, pady=10)
        
  
        columns = ("Название", "Жанр", "Год", "Рейтинг")
        self.tree = ttk.Treeview(self.root, columns=columns, show="headings", height=15)
        
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150)
        
        self.tree.grid(row=3, column=0, columnspan=5, padx=10, pady=10)
        
    
        Button(self.root, text="Удалить выбранный фильм", command=self.delete_movie, bg="lightcoral").grid(row=4, column=0, columnspan=5, pady=10)
    
    def add_movie(self):
        title = self.title_entry.get().strip()
        genre = self.genre_entry.get().strip()
        year = self.year_entry.get().strip()
        rating = self.rating_entry.get().strip()
        
    
        if not title or not genre:
            messagebox.showerror("Ошибка", "Название и жанр не могут быть пустыми!")
            return
        
        
        try:
            year = int(year)
        except ValueError:
            messagebox.showerror("Ошибка", "Год должен быть числом!")
            return
        
        
        try:
            rating = float(rating)
            if rating < 0 or rating > 10:
                messagebox.showerror("Ошибка", "Рейтинг должен быть от 0 до 10!")
                return
        except ValueError:
            messagebox.showerror("Ошибка", "Рейтинг должен быть числом!")
            return
        
        
        movie = {"title": title, "genre": genre, "year": year, "rating": rating}
        self.movies.append(movie)
        self.save_data()
        
       
        self.title_entry.delete(0, END)
        self.genre_entry.delete(0, END)
        self.year_entry.delete(0, END)
        self.rating_entry.delete(0, END)
        
        self.update_table()
        messagebox.showinfo("Успех", f"Фильм '{title}' добавлен!")
    
    def delete_movie(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Внимание", "Выберите фильм для удаления!")
            return
        
        if messagebox.askyesno("Подтверждение", "Удалить выбранный фильм?"):
           
            values = self.tree.item(selected[0])['values']
           
            for i, movie in enumerate(self.movies):
                if movie['title'] == values[0] and movie['year'] == values[2]:
                    del self.movies[i]
                    break
            
            self.save_data()
            self.update_table()
            messagebox.showinfo("Успех", "Фильм удален!")
    
    def update_table(self):
       
        for item in self.tree.get_children():
            self.tree.delete(item)
        
       
        genre_filter = self.filter_genre.get().strip().lower()
        year_filter = self.filter_year.get().strip()
        
        
        filtered = self.movies
        if genre_filter:
            filtered = [m for m in filtered if genre_filter in m['genre'].lower()]
        if year_filter:
            try:
                year_int = int(year_filter)
                filtered = [m for m in filtered if m['year'] == year_int]
            except:
                pass
        
       
        for movie in filtered:
            self.tree.insert("", END, values=(movie['title'], movie['genre'], movie['year'], movie['rating']))
    
    def reset_filters(self):
        self.filter_genre.delete(0, END)
        self.filter_year.delete(0, END)
        self.update_table()
    
    def save_data(self):
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(self.movies, f, ensure_ascii=False, indent=2)
    
    def load_data(self):
        if os.path.exists(self.data_file):
            with open(self.data_file, 'r', encoding='utf-8') as f:
                self.movies = json.load(f)


if __name__ == "__main__":
    root = Tk()
    app = MovieLibrary(root)
    root.mainloop()