# -*- coding: utf-8 -*-
"""Автотесты. Запуск: python test_bot.py"""
import time
from provider_bot import classify, normalize, ProviderBot, KB

TESTS = [
 ("Привет","greeting"),("Здравствуйте!","greeting"),("добрый день","greeting"),("Доброе утро","greeting"),
 ("не работает интернет","no_internet"),("Нет интернета, что делать?","no_internet"),("пропал инет","no_internet"),
 ("интернет отвалился","no_internet"),("у меня нет сети","no_internet"),("инет не пашет","no_internet"),
 ("какие у вас тарифы","tariff"),("сколько стоит интернет","tariff"),("хочу сменить тариф","tariff"),
 ("цена подключения","tariff"),("хочу подключить интернет","tariff"),
 ("как оплатить интернет","payment"),("где посмотреть баланс","payment"),("у меня задолженность?","payment"),
 ("хочу пополнить счет","payment"),("как заплатить за интернет","payment"),
 ("интернет тормозит","speed"),("низкая скорость вечером","speed"),("медленно грузятся сайты","speed"),("высокий пинг в играх","speed"),
 ("как настроить роутер","router"),("не работает вайфай","router"),("забыл пароль от wifi","router"),("роутер мигает красным","router"),
 ("позовите оператора","operator"),("хочу поговорить с человеком","operator"),("соедините со специалистом","operator"),
 ("где ваш офис","contacts"),("какой график работы","contacts"),("телефон поддержки","contacts"),("адрес офиса","contacts"),
 ("у вас авария?","outage"),("когда закончатся работы на сети","outage"),
 ("пока","goodbye"),("до свидания","goodbye"),("спасибо!","thanks"),("благодарю","thanks"),
 ("здрасьте","greeting"),("инет отвалился вечером","no_internet"),("хочу закинуть денюжку на счет","payment"),
 ("всё висит и лагает","speed"),("вай фай не ловит","router"),("денежки кончились, как быть","payment"),("интернет умер","no_internet"),
 ("подключите цифровое телевидение","tv"),("не показывает тв приставка","tv"),
 ("хотим видеонаблюдение в офисе","video"),("нужно поставить камеры","video"),
 ("услуги для юридических лиц","b2b"),("нужен выделенный канал для бизнеса","b2b"),("ит аутсорсинг","b2b"),
 ("фывфыв", None),
]
ok, misses = 0, []
for phrase, expected in TESTS:
    got = classify(normalize(phrase))
    if got == expected:
        ok += 1
    else:
        misses.append((phrase, expected, got))
print(f"Интентов: {len(KB)} | Тестов: {len(TESTS)} | Верно: {ok} | Точность: {ok/len(TESTS)*100:.1f}%")
print("Промахи:")
for m in misses:
    print("  ", m)
b = ProviderBot(); b.respond("абракадабра")
d1 = b.respond("да")
b2 = ProviderBot(); b2.respond("абракадабра")
d2 = b2.respond("нет")
print("Контекст да/нет:", "PASS" if d1.startswith("Соединяю") and d2.startswith("Хорошо") else "FAIL")
t0 = time.perf_counter()
for _ in range(2000):
    classify(normalize("не работает интернет, что делать"))
print(f"Среднее время классификации: {(time.perf_counter()-t0)/2000*1000:.3f} мс")
