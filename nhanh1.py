tasks = []

def add_task(title):
    task = {"title": title, "done": False}
    tasks.append(task)
    print(f"Đã thêm công việc: {title}")

if __name__ == "__main__":
    add_task("Học quy trình Git & GitHub")
    add_task("Hoàn thành bài tập 4 nhánh")