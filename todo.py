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

if __name__ == "__main__":
    add_task("Học quy trình Git & GitHub")
    add_task("Hoàn thành bài tập 4 nhánh")
    complete_task(0)
    list_tasks()