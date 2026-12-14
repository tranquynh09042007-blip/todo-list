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

if __name__ == "__main__":
    add_task("Học quy trình Git & GitHub")
    add_task("Hoàn thành bài tập 4 nhánh")
    list_tasks()