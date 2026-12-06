import json
import os

FILE_PATH="book.json"

def load_books():
    if not os.path.exists(FILE_PATH):
        return {}
    try:
        with open(FILE_PATH,"r",encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}

def save_books(books):
    with open(FILE_PATH,"w",encoding="utf-8") as f:
        json.dump(books,f,ensure_ascii=False,indent=2)

def add_book(books):
    bid=input("输入图书编号：").strip()
    if bid in books:
        print("编号已存在！")
        return
    name=input("图书名称：").strip()
    author=input("作者：").strip()
    try:
        count=int(input("库存数量："))
    except ValueError:
        print("数量必须是数字！")
        return
    books[bid]={"name":name,"author":author,"count":count}
    print("添加成功")

def search_book(books):
    keyword=input("输入书名搜索：").strip()
    res=[(k,v) for k,v in books.items() if keyword in v["name"]]
    if not res:
        print("没有找到")
        return
    for k,v in res:
        print(f"编号:{k},书名:{v['name']},作者:{v['author']},库存:{v['count']}")

def modify_book(books):
    bid=input("要修改的图书编号：").strip()
    if bid not in books:
        print("不存在该图书")
        return
    book=books[bid]
    book["name"]=input(f"新书名（原：{book['name']}）：") or book["name"]
    book["author"]=input(f"新作者（原：{book['author']}）：") or book["author"]
    cnt_str=input(f"新库存（原：{book['count']}）：")
    if cnt_str:
        try:
            book["count"]=int(cnt_str)
        except ValueError:
            print("数量无效，不修改库存")
    print("修改完成")

def delete_book(books):
    bid=input("输入要删除的编号：").strip()
    if bid in books:
        del books[bid]
        print("删除成功")
    else:
        print("图书不存在")

def show_all(books):
    if not books:
        print("暂无图书")
        return
    for k,v in books.items():
        print(f"编号:{k},书名:{v['name']},作者:{v['author']},库存:{v['count']}")

def main():
    books=load_books()
    while True:
        print("\n====图书管理系统====")
        print("1 添加图书")
        print("2 搜索图书")
        print("3 修改图书")
        print("4 删除图书")
        print("5 查看全部")
        print("0 退出")
        opt=input("请选择：").strip()
        if opt=="1":
            add_book(books)
        elif opt=="2":
            search_book(books)
        elif opt=="3":
            modify_book(books)
        elif opt=="4":
            delete_book(books)
        elif opt=="5":
            show_all(books)
        elif opt=="0":
            save_books(books)
            print("数据已保存，退出")
            break
        else:
            print("输入选项错误")

if __name__=="__main__":
    main()
