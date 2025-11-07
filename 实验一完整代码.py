class Book:
    def __init__(self, ID, title, author, press, rentable):
        self.ID = ID
        self.title = title
        self.author = author
        self.press = press
        self.rentable = rentable
        self.rent_count = 0



class User:
    def __init__(self, name):
        self.name = name

class Admin(User):
    pass

renter = {}
borrow_history = {}

all_books = []

class Library:
    def add_book(self, user, ID, title, author, press, rentable):
        if not isinstance(user, Admin):
            print("权限不足：只有管理员可以添加图书。")
            return

        for book in all_books:
            if book.ID == ID:
                print("%s已经在书库内，无法重复添加" % title)
                return
        new_book = Book(ID, title, author, press, rentable)
        all_books.append(new_book)
        print("成功添加%s到书库" % title)

    def research_w(self, writer):
        aim_book = []
        for book in all_books:
            if book.author == writer:
                aim_book.append(book)
        return aim_book

    def research_t(self, title):
        aim_book = []
        for book in all_books:
            if title in book.title:
                aim_book.append(book)
        return aim_book

    def change_detail(self, user, ID):
        if not isinstance(user, Admin):
            print("权限不足：只有管理员可以修改图书信息。")
            return

        for book in all_books:
            if book.ID == ID:
                while True:
                    kind = input("请输入要修改的属性 或 输入 'done' 结束修改:")
                    if kind == 'done':
                        break
                    elif kind == "title":
                        book.title = input("请输入新的书名: ")
                    elif kind == "author":
                        book.author = input("请输入新的作者: ")
                    elif kind == "rentable":
                        book.rentable = input("请输入可借状态: ")
                    else:
                        print("输入类型无效，请重新输入。")
                return
        print("未找到 ID 为 %d 的图书。" % ID)

    def delete_book(self, user, ID):
        if not isinstance(user, Admin):
            print("权限不足：只有管理员可以删除图书。")
            return

        for book in all_books:
            if book.ID == ID:
                if book.rentable:
                    all_books.remove(book)
                    print("%s已被删除" % book.title)
                else:
                    print("%s已被借阅，无法删除" % book.title)
                break
        print("%d没有找到此ID的图书,无法操作" % ID)

    def rent_book(self, ID, name):
        for book in all_books:
            if book.ID == ID:
                if book.rentable:
                    book.rentable = False
                    renter[ID] = name
                    book.rent_count += 1

                    if name not in borrow_history:
                        borrow_history[name] = []
                    borrow_history[name].append(ID)

                    print("%s借阅成功，借阅人是%s" % (book.title, name))
                else:
                    print("%s借阅失败，该书不可借阅" % book.title)
                return


    def return_book(self, ID):
        for book in all_books:
            if book.ID == ID:
                book.rentable = True
                print("%s已归还" % book.title)
                del renter[ID]
                return

    def get_book_rent_count(self, ID):
        for book in all_books:
            if book.ID == ID:
                print(f"图书 ID {ID} ({book.title}) 的总借阅次数为: {book.rent_count}")
                return book.rent_count
        print(f"未找到 ID 为 {ID} 的图书。")
        return 0

    def get_user_borrow_history(self, name):
        if name in borrow_history:
            book_ids = borrow_history[name]
            history_titles = [book.title for book in all_books if book.ID in book_ids]

            print(f"借阅人 {name} 的历史借阅图书 ID: {book_ids}")
            print(f"借阅人 {name} 的历史借阅书名: {history_titles}")
            return borrow_history[name]

        print(f"未找到借阅人 {name} 的历史借阅记录。")
        return []