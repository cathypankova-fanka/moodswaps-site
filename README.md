# MoodSwaps — сайт

Статический сайт moodswaps.com: «Clothing made to be played with».
Заказы принимаются в Instagram [@la.fanka](https://www.instagram.com/la.fanka/) и по почте hello@moodswaps.com.

## Как устроено

| Файл | Что внутри |
| --- | --- |
| `data/catalog.json` | Коллекции, товары, цены, опции, описания |
| `data/story.json` | История Kate & Anna и шаги «How it's made» |
| `build.py` | Собирает `index.html` из JSON |
| `styles.css`, `app.js` | Оформление, переключатель настроения, конструктор шапки, окно заказа |
| `img/` | Логотип, фото товаров и истории |
| `data/shopify.json` | Исходная выгрузка из Shopify (для справки) |

## Как поменять цену, текст или товар

1. Отредактируйте `data/catalog.json` (или `data/story.json`).
2. Запустите `python3 build.py`.
3. Закоммитьте и запушьте — сайт обновится после деплоя.

## Локальный просмотр

```bash
python3 -m http.server 4321
```

Затем откройте http://localhost:4321.
