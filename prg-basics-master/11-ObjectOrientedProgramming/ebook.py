class EBook:

  def __init__(self, title, author, pages):
    self.title = title
    self.author = author
    self.pages = pages
    self.current_page = 1
    self.is_open = False

  def open(self):
    self.is_open = True

  def close(self):
    self.is_open = False

  def next_page(self):
    if self.is_open:
      if self.current_page < self.pages:
        self.current_page += 1
      else:
        print("You have reached the end of the book.")
    else:
      print("Cannot turn the page. The book is closed.")

  def previous_page(self):
    if self.is_open:
      if self.current_page > 1:
        self.current_page -= 1
      else:
        print("You are already on the first page.")
    else:
      print("Cannot turn the page. The book is closed.")

  def show_status(self):
    status = "open" if self.is_open else "closed"
    print(f"Title: {self.title}")
    print(f"Author: {self.author}")
    print(f"Pages: {self.pages}")
    print(f"Current page: {self.current_page} (book is {status})\n")
