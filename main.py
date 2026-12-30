from multiprocessing import Process, Queue


def process_file(file_path, result_queue):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            count = sum(1 for line in file)

        result_queue.put(f"{file_path}: {count} lines")

    except FileNotFoundError:
        result_queue.put(f"{file_path}: файл не найден")

    except (OSError, UnicodeError) as error:
        result_queue.put(f"{file_path}: ошибка чтения — {error}")


class FileProcessor:
    def __init__(self, file_paths):
        self.file_paths = file_paths
        self.result_queue = Queue()
        self.processes = []

    def run(self):
        if not self.file_paths:
            print("Список файлов пуст")
            return

# Запуск процессов
        for file_path in self.file_paths:
            process = Process(
                target=process_file,
                args=(file_path, self.result_queue)
            )
            self.processes.append(process)
            process.start()

# Получение результатов
        for _ in self.processes:
            print(self.result_queue.get())

# Ожидание завершения процессов
        for process in self.processes:
            process.join()


def main():
    print("1. Обработка файлов")
    print("2. Проверка пустого списка")
    print("3. Проверка отсутствующего файла")

    choice = input("Выберите вариант: ")

    if choice == "1":
        file_paths = ["file1.txt", "file2.txt", "file3.txt"]
    elif choice == "2":
        file_paths = []
    elif choice == "3":
        file_paths = ["file1.txt", "file2.txt", "file4.txt"]
    else:
        print("Неверный выбор")
        return

    processor = FileProcessor(file_paths)
    processor.run()


if __name__ == "__main__":
    main()