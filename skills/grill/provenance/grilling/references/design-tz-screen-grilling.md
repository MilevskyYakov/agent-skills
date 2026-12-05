# Design-TZ screen grilling pattern

Use when the user is turning a product/app flow into a designer/agent-ready screen-by-screen technical brief.

## Core lesson

Do not over-engineer the screen template. the user wants a user-journey document, not an API/state-machine spec.

Preferred structure:

1. Big path by user role, e.g. `Путь клиента, который покупает альбом`, `Путь гостя`, `Личный кабинет/состояния`.
2. Blocks inside the path, e.g. `Онбординг перед регистрацией`, `Регистрация / вход`, `Развилка после входа`, `Создание / заполнение альбома`.
3. Screens/states inside each block, in sequence.

## Screen template

Use only these fields by default:

- `Название экрана`
- `Цель экрана`
- `Статус текста`
- `Полный текст на экране / черновые формулировки`
- `Основные элементы интерфейса`
- `Основная кнопка / действие`
- `Вторичные действия`

Do **not** add by default:

- screen IDs;
- who sees it;
- when shown;
- transition rules;
- error/state matrices;
- visual requirements;
- forbidden actions.

Those can exist in other docs, but they make this artifact too heavy.

## Text status

Always distinguish text maturity:

- `Финальный текст` — paste exact copy directly in the screen section.
- `Черновик` — meaning is accepted, wording/layout still being worked.
- `Нужно написать` — purpose and UI exist, copy is missing.

Never write “see text in file” when copy is accepted. Paste the full text into the screen description.

