from 实验一完整代码 import *
print("--- 初始化测试数据 ---")
admin_user = Admin("Alice (Admin)")
normal_user = User("Bob")
library = Library()

renter = {}
borrow_history = {}
all_books = []

print("--- 1. 添加图书测试 ---")

library.add_book(admin_user, 101, "Python编程", "Guido", "人民邮电出版社", True)
library.add_book(admin_user, 102, "数据结构与算法", "DS Author", "清华大学出版社", True)
library.add_book(admin_user, 103, "高等数学", "Math Author", "高教出版社", True)

library.add_book(admin_user, 101, "Python编程", "Guido", "人民邮电出版社", True)

print("\n--- 权限不足测试：普通用户尝试添加 ---")
library.add_book(normal_user, 104, "非法图书", "Unknown", "非法出版社", True)


print("--- 2. 查询图书测试 ---")

print("\n--- 按作者 'Guido' 查询 ---")
results_w = library.research_w("Guido")
for book in results_w:
    print(f"找到图书: ID={book.ID}, 标题={book.title}, 作者={book.author}")

print("\n--- 按书名包含 '结构' 查询 ---")
results_t = library.research_t("结构")
for book in results_t:
    print(f"找到图书: ID={book.ID}, 标题={book.title}, 作者={book.author}")


print("--- 3. 借阅与归还测试 ---")

print("\n--- Bob 借阅 ID 101 ---")
library.rent_book(101, normal_user.name)

print("\n--- Bob 借阅 ID 102 ---")
library.rent_book(102, normal_user.name)

print("\n--- 尝试重复借阅 ID 101 ---")
library.rent_book(101, "Another User")

print("\n--- 归还 ID 101 ---")
library.return_book(101)


print("--- 4. 修改图书信息测试 ---")

print("\n--- 权限不足测试：普通用户尝试修改 ---")
library.change_detail(normal_user, 103)

print("\n--- 请手动输入以下内容以修改 ID 103 的信息 ---")
print("  - 步骤一：请输入要修改的属性，输入: author")
print("  - 步骤二：请输入新的作者，输入: New Math Author")
print("  - 步骤三：请输入 'done' 结束修改，输入: done")
library.change_detail(admin_user, 103)
results_w = library.research_w("New Math Author")
if results_w:
    print(f"ID 103 修改后的作者: {results_w[0].author}")

print("--- 5. 删除图书测试 ---")

library.delete_book(admin_user, 103)

library.delete_book(admin_user, 102)

library.delete_book(admin_user, 999)

print("--- 6. 统计和历史记录测试 ---")

print("\n--- Bob 再次借阅 ID 101 ---")
library.rent_book(101, normal_user.name)

print("\n--- 获取 ID 101 的借阅次数 ---")
library.get_book_rent_count(101)

print("\n--- 获取用户 Bob 的借阅历史 ---")
library.get_user_borrow_history(normal_user.name)

print("\n--- 获取用户 John 的借阅历史 ---")
library.get_user_borrow_history("John")

print("\n" + "=" * 30)
print("--- 测试结束 ---")