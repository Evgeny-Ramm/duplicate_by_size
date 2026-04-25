import os

def find_all_files(directory):
    """Возвращает список кортежей (полный_путь, размер_байт) для всех файлов."""
    results = []                     # новая переменная – пустой список для результатов
    for root, dirs, files in os.walk(directory):   # root – текущая папка, dirs – подпапки, files – имена файлов
        for file in files:           # file – имя одного файла
            full_path = os.path.join(root, file)   # полный путь к файлу
            try:
                size = os.path.getsize(full_path)   # размер в байтах
                results.append((full_path, size))  # добавляем кортеж (путь, размер) в список
            except OSError:
                continue             # если файл не читается, пропускаем
    return results

def group_by_size(files_with_sizes):
    """Группирует файлы по размеру, возвращает словарь {размер: [список_путей]}."""
    groups = {}                      # новая переменная – пустой словарь
    for path, size in files_with_sizes:   # path – путь, size – размер (распаковываем кортеж)
        if size not in groups:       # если такого размера ещё нет в словаре
            groups[size] = []        # создаём новый список
        groups[size].append(path)    # добавляем путь в список для этого размера
    return groups

def main():
    directory = input("Введите путь к папке: ").strip()
    if not os.path.isdir(directory):
        print("Ошибка: папка не существует")
        return

    files_with_sizes = find_all_files(directory)   # вызываем функцию, получаем список кортежей
    grouped = group_by_size(files_with_sizes)      # группируем, получаем словарь

    found = False
    for size, path_list in grouped.items():        # size – размер, path_list – список путей
        if len(path_list) > 1:
            found = True
            print(f"\nРазмер {size} байт:")
            for path in path_list:
                print(f"  {path}")
    if not found:
        print("Дубликатов по размеру не найдено.")

if __name__ == "__main__":
    main()
