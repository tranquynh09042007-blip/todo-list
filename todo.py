tasks = []

def add_task(title):
    task = {"title": title, "done": False}
    tasks.append(task)
    print(f"Đã thêm công việc: {title}")

def list_tasks():
    if not tasks:
        print("Danh sách công việc đang trống.")
        return
    print("\n--- DANH SÁCH CÔNG VIỆC ---")
    for idx, task in enumerate(tasks, start=1):
        status = "✔" if task["done"] else "✘"
        print(f"{idx}. [{status}] {task['title']}")

def complete_task(index):
    if 0 <= index < len(tasks):
        tasks[index]["done"] = True
        print(f"Đã hoàn thành: {tasks[index]['title']}")
    else:
        print("Số thứ tự công việc không hợp lệ.")

def delete_task(index):
    if 0 <= index < len(tasks):
        removed = tasks.pop(index)
        print(f"Đã xóa công việc: {removed['title']}")
    else:
        print("Số thứ tự công việc không hợp lệ.")

def main():
    while True:
        print("\n1. Thêm | 2. Xem | 3. Hoàn thành | 4. Xóa | 0. Thoát")
        choice = input("Chọn chức năng: ")
        if choice == "1":
            add_task(input("Nhập tên công việc: "))
        elif choice == "2":
            list_tasks()
        elif choice == "3":
            complete_task(int(input("Nhập số thứ tự cần hoàn thành: ")) - 1)
        elif choice == "4":
            delete_task(int(input("Nhập số thứ tự cần xóa: ")) - 1)
        elif choice == "0":
            break
        else:
            print("Lựa chọn không hợp lệ.")

if __name__ == "__main__":
    main()