import whois
import re
from datetime import datetime

def is_valid_domain(domain):
    pattern = r'^([a-zA-Z0-9]([a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?\.)+[a-zA-Z]{2,}$'
    return re.match(pattern, domain) is not None

def get_domain_info(domain):
    try:
        w = whois.whois(domain)
    except Exception as e:
        print(f"Ошибка при запросе WHOIS: {e}")
        return

    print(f"\nИнформация о домене: {domain}\n" + "="*50)

    fields = {
        "Регистратор": w.registrar,
        "Владелец": w.name,
        "Организация": w.org,
        "Страна": w.country,
        "Город": w.city,
        "Email": w.email,
        "Дата создания": w.creation_date,
        "Дата окончания": w.expiration_date,
        "Дата обновления": w.updated_date,
        "DNS-серверы": w.name_servers,
        "Статус": w.status,
        "WHOIS-сервер": w.whois_server,
    }

    for key, value in fields.items():
        if value is None or value == "" or value == []:
            print(f"{key}: <нет данных>")
        elif isinstance(value, list):
            formatted_values = []
            for v in value:
                if isinstance(v, datetime):
                    formatted_values.append(v.strftime("%Y-%m-%d %H:%M:%S"))
                else:
                    formatted_values.append(str(v))
            print(f"{key}: {', '.join(formatted_values) if formatted_values else '<нет данных>'}")
        elif isinstance(value, datetime):
            print(f"{key}: {value.strftime('%Y-%m-%d %H:%M:%S')}")
        else:
            print(f"{key}: {value}")

if __name__ == "__main__":
    domain_input = input("Введите домен (пример: pixikdev.fun): ").strip()
    if not is_valid_domain(domain_input):
        print("Неверный формат домена.")
    else:
        get_domain_info(domain_input)