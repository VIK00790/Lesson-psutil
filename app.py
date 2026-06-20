import psutil 
import time 
from datetime import datetime 
 
# --- Функции для получения информации --- 
 
def get_cpu_info(): 
    """Собирает информацию о загрузке CPU.""" 
    # Текущая загрузка CPU за 1 секунду 
    cpu_percent = psutil.cpu_percent(interval=1) 
    # Средняя загрузка (доступна только на Unix-системах) 
    try: 
        load_avg = psutil.getloadavg() 
        avg1, avg5, avg15 = load_avg 
    except AttributeError: 
        avg1, avg5, avg15 = "N/A", "N/A", "N/A" 
    return {
        "percent": cpu_percent, 
        "avg1": avg1, 
        "avg5": avg5, 
        "avg15": avg15
    } 
 
def get_memory_info(): 
    """Собирает информацию об использовании памяти (RAM).""" 
    memory = psutil.virtual_memory() 
    total_gb = memory.total / (1024 ** 3) 
    available_gb = memory.available / (1024 ** 3) 
    used_gb = memory.used / (1024 ** 3) 
    percent_used = memory.percent 
    return {
        "total_gb": total_gb, 
        "available_gb": available_gb, 
        "used_gb": used_gb, 
        "percent_used": percent_used
    } 
 
def get_disk_info(path="/"): 
    """Собирает информацию об использовании диска.""" 
    disk_usage = psutil.disk_usage(path) 
    total_gb = disk_usage.total / (1024 ** 3) 
    free_gb = disk_usage.free / (1024 ** 3) 
    used_gb = disk_usage.used / (1024 ** 3) 
    percent_used = disk_usage.percent 
    return {
        "path": path, 
        "total_gb": total_gb, 
        "free_gb": free_gb, 
        "used_gb": used_gb, 
        "percent_used": percent_used
    } 
 
def get_network_info(): 
    """Собирает информацию об использовании сети.""" 
    net_io = psutil.net_io_counters() 
    bytes_sent = net_io.bytes_sent / (1024 ** 2)  # MB
    bytes_recv = net_io.bytes_recv / (1024 ** 2)  # MB
    return {
        "sent_mb": bytes_sent, 
        "recv_mb": bytes_recv
    } 
 
# --- Функция для печати информации --- 
 
def print_system_info(): 
    """Печатает собранную информацию о системе.""" 
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S") 
    print(f"--- Мониторинг Ресурсов ---") 
    print(f"Время: {timestamp}\n") 
 
    cpu_data = get_cpu_info() 
    print("CPU:") 
    print(f"  Загрузка: {cpu_data['percent']:.1f}%") 
    print(f"  Load Avg (1/5/15 мин): {cpu_data['avg1']}, {cpu_data['avg5']}, {cpu_data['avg15']}") 
    print()
 
    mem_data = get_memory_info() 
    print("Память (RAM):") 
    print(f"  Всего: {mem_data['total_gb']:.2f} ГБ") 
    print(f"  Использовано: {mem_data['used_gb']:.2f} ГБ ({mem_data['percent_used']:.1f}%)") 
    print(f"  Доступно: {mem_data['available_gb']:.2f} ГБ") 
    print()
 
    disk_path_to_monitor = "/" if psutil.LINUX else "C:\\" # Простая проверка ОС 
    disk_data = get_disk_info(disk_path_to_monitor) 
    print(f"Диск ({disk_data['path']}):") 
    print(f"  Всего: {disk_data['total_gb']:.2f} ГБ") 
    print(f"  Использовано: {disk_data['used_gb']:.2f} ГБ ({disk_data['percent_used']:.1f}%)") 
    print(f"  Свободно: {disk_data['free_gb']:.2f} ГБ") 
    print()
 
    net_data = get_network_info() 
    print("Сеть:") 
    print(f"  Отправлено: {net_data['sent_mb']:.2f} МБ") 
    print(f"  Получено: {net_data['recv_mb']:.2f} МБ") 
    print("\n" + "="*40 + "\n") 
 
# --- Основная часть программы --- 

if __name__ == "__main__":
    # 1. Установить интервал обновления
    update_interval = 2  # секунды
    
    print("Запуск мониторинга... (нажмите Ctrl+C для остановки)\n")
    
    try:
        # 2. Бесконечный цикл обновления
        while True:
            print_system_info()
            # 3. Пауза перед следующим обновлением
            time.sleep(update_interval)
            
    except KeyboardInterrupt:
        # 4. Обработка прерывания пользователем
        print("\nПрограмма завершена пользователем.")