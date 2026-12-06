# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

For visual categorization of changes emojis are used in accordance with [gitmoji](https://gitmoji.dev).

## [0.33.5]

### 🐛 Fixed
#### cli.terminalyzer
- Commands info labels parsed as Rich styles.

## [0.33.4] - 2026-12-05

### ✨ Added
#### validators
- Use [python-iso639](https://github.com/jacksonllee/iso639) package to validate `LanguageCode`.
- Python 3.15 support.

### 🐛 Fixed
#### validators
- Non `str` types validation.

## [0.33.3] - 2026-11-06

### ✨ Added
#### cli.messages
- Messages generator now can build messages in Rich format.

### 🎨 Changed
#### functions.data
- Improve typing for `zerotify()`. Also this method now convert string with only spaces into `None`.

### 🐛 Fixed
#### cli.messages
- All message escaped instead only message type.
- Origin without square brackets if no message type. 
#### cli.text_styler
- Table rendered only for 80 characters in width.
#### functions
- In some cases `atomic_write()` can save temporary files.

## [0.33.2] - 2026-11-02

### 🐛 Fixed

#### cli.messages
- Unescaped message type.
- Debug and info messages colors switched.
#### cli.text_styler
- Rich highlight enabled by default.
#### functions.decorators
- Missing boud function annotation for `run_before_method()`.

## [0.33.1] - 2026-10-28

### ✨ Added
#### validators
- JSON-unserializable objects now can be dumped with `str()` and also can be redefined.
- Validator `LanguageCode` for [ISO 639-3](https://iso639-3.sil.org).

## [0.33.0] - 2026-10-26

### ✨ Added
#### validators
- All validators now can be used as [pydantic](https://github.com/pydantic/pydantic) annotations.
- Validators for [packaging](https://pypi.org/project/packaging) `Version` and `SpecifierSet`.
- Validators for exists file and directory.

### 🎨 Changed
- Minimal supported **Python** raised to 3.13.
- All enumerations renamed in accordance with [PEP 435](https://peps.python.org/pep-0435).
- Dependencies separated in optional groups.
- Exceptions now replaced at modules roots in `exceptions` submodule.
- Logger now can used without `cli` dependencies (unstyled output).
#### cli.text_styler
- `TextStyler` now is serve to HTML-Rich-ANSI styles conversion and presets generation.
#### engine.config
- Module renamed to `config` from `configurator`.
- Migration to [pydantic-settings](https://github.com/pydantic/pydantic-settings).
- `Config` now isn't singleton.
- Support many config sources.
- Switched in read-only mode.
- Support values from environment variables and *.toml files.
#### validators
- Validator `ValidPath` renamed to `ExistingPath`.
- Validator `All` renamed to `Any`.

### 🗑️ Deprecated
- Module `engine.bus`.

### 🔥 Removed
- Module `telebot_utils`.
#### cli.text_styler
- Presets with `FastStyler`.
#### functions.decorators
- Decorator `deprecated()`.
#### validators
- Validator `Number`.

### 🐛 Fixed
#### validators
- False positive `Datetime` validator.
- Validator `Float` false positiove on non-human floats as `1.` or `.5`.
- Validator `Path` ignored platform.

## [0.32.0] - 2026-10-12

### ✨ Added
#### cli.terminalyzer
- Handlers now can accept positional and named additional arguments.
- Method `run_handler()` in command entity.
- Property `is_handled` to command entity.

### 🎨 Changed
- Module `cli.templates.bus` reworked as `cli.messages`.
#### cli.terminalyzer
- Rename `parse_parameters()` to `parse_command()`.
#### engine.patcher
- Module fully rewritten.

### 🔥 Removed
- Module `cli.templates`.

### 🐛 Fixed
#### cli.messages
- URL validation for scheme `file://` failed (upstream for `validators>=0.36`).
#### engine.configurator
- Config instance initialization failure.

## [0.31.1] - 2026-09-23

### 🎨 Changed
#### cli.templates.bus
- Messages types now printed in lower case.

### 🐛 Fixed
- Many spelling issues with [typos](https://github.com/crate-ci/typos).

## [0.31.0] - 2026-09-17

### ✨ Added
#### cli.terminalyzer
- Method `parse_parameters()` now may automatically split input parameters from string by `shlex.split()`.
- Now handlers available in commands modules.
- Raising exception `NamedParameterMissingInModelError` while named parameter required from entity.

### 🎨 Changed
#### cli.terminalyzer
- Method `set_commands_groups()` renamed to `set_models_groups()`.
- Helper method `generate_command_info()` renamed to `generate_model_info()`.

### 🗑️ Deprecated
- Module `telebot_utils` planned to remove in future versions.

## [0.30.4] - 2026-09-15

### ✨ Added
#### functions.data.dictionary
- Функция `deep_merge()` для глубокого слияния многоуровневых словарей.

## [0.30.3] - 2026-09-14

### ✨ Added
#### web_requestor
- Оператор авторизации `Bearer` получил метод `get_jwt_expiration_date()`.
- Оператору авторизации добавлено свойство, представляющее сам метод авторизации.

## [0.30.2] - 2026-09-10

### 🐛 Fixed
#### cli.terminalyzer
- Аргументы позиций обрабатывались перед именованными параметрами базовой позиции.
- Не осуществлялась проверка блокировки параметра позиции.

#### telebot_utils.cache
- Невозможно кэшировать файл.

#### web_requestor
- Попытка смены протокола прокси могла проводиться для любого протокола, а не только HTTP / HTTPS.

## [0.30.1] - 2026-09-08

### ✨ Added
#### cli.terminalyzer
- Метод `get_position_named_parameter()` для получения сущностей гарантированно именованных параметров позиции.

### 🎨 Changed
#### cli.terminalyzer
- Для сущностей флагов снова возвращается основное имя флага вместо `True`.

## [0.30.0] - 2026-09-08

### ✨ Added
#### cli
- Модуль `progress_indicator` для индикации прогресса в терминале на основе протокола **OSC 9;4**.
#### cli.templates
- В модуле `bus` добавлен шаблон вывода для отладочного сообщения.
#### cli.terminalyzer
- Во время парсинга команды теперь проверяется использование всех переданных параметров.
- Модели команд теперь можно объединять в группы.
- Реализованы супергруппы для упрощённого объектного именования команд.
- Модуль помощи получил широкие настройки кастомизации, удалён весь текст в пользу схематичности.
- Описания параметров и позиций теперь поддерживают простую HTML разметку благдаря `text_styler`.
#### cli.text_styler
- Переименована функция форматирования текста из HTML: `get_styled_text_from_html()`.
#### engine.configurator
- Асинхронный режим отслеживания изменений.
#### functions.dictionary
- Функция `insert_item()` для вставки пары ключ-значение в словарь после определённого ключа.
- Функция `lower_keys()`, приводящая строковые ключи в нижний регистр.
#### web_requestor
- Реализован оператор авторизации, управляющий заголовком _Authorization_.
- Добавлена поддержка запросов `DELETE`.
- Заданный интервал между запросами теперь выдерживается автоматически.

### 🎨 Changed
- Минимальная поддерживаемая версия **Python** теперь 3.12.
- Модули переименованы в соответствии с [PEP 8](https://peps.python.org/pep-0008).
- Исправлено множество затенений встроенных ключевых компонентов Python, в связи с чем переименованы некоторые аргументы.
#### cli.terminalyzer
- Полностью переработан алгоритм генерации моделей команд в сторону повышенной надёжности.
#### engine.configurator
- Контейнер теперь использует только валидируемые посредством [pydantic](https://github.com/pydantic/pydantic) представления.
#### functions
- Функции переименованы в соответствии с [PEP 8](https://peps.python.org/pep-0008).
- Функции работы с файлами вынесены в подмодули `json`, `text` и `yaml`.
- Функции работы со строками и словарями вынесены в подмодули `string` и `dictionary` соответственно.
- Из названий функций работы со словарями удалено слово _Dictionary_.
#### functions.filesystem.text
- Параметр **strip** теперь принимает уровень обработки.
#### web_requestor
- В классе `WebConfig` метод `generate_user_agent()` теперь может принимать строку, а не только последовательности строк.
- Управление всеми заголовками вынесено в свойство `headers`.
- Оптимизированы попытки парсинга JSON внутри `WebResponse` через библиотеку [orjson](https://github.com/ijl/orjson).
- По умолчанию убран интервал между запросами.
#### validators
- Базовый валидатор вынесен в подмодуль `base`, а сами валидаторы – в `types`.
- Изменены рекомендации по именованию валидаторов.

### 🔥 Removed
#### engine.bus
- Методы генерации текстовых представлений и вывода в консоль.
#### functions.data.dictionary
- Функция `Merge()`.
#### functions.filesystem
- Функция `ListDir()`.

### 🐛 Fixed
#### cli.terminalyzer
- При ожидании пути возникала ошибка сравнения типа `Path` и его производных.
#### web_requestor
- Объект `WebConfig` не отдавал заголовки **Client Hints**.
- Запросы типа **POST** через [requests](https://github.com/psf/requests) ошибочно выполнялись как **GET**.

## [0.29.0] - 2026-08-05

### ✨ Added
#### Functions.Data
- Добавлена функция `InsertDictionaryAfterKey()` для вставки одного словаря внутрь другого после определённого ключа.
#### Functions.System
- Функция `Clear()` теперь может сохранять буфер прокрутки сессии терминала через соответствующий параметр.
#### WebRequestor
- Для `WebConfig` добавлен метод `set_header()`, а метод `add_header()` теперь запрещает переопределение заголовка. Также реализовано соответствующее исключение `HeaderRedefiningError`.
- В `WebResponse` реализовано хранилище заголовков ответа.
- Добавлен метод для разрешения запросов **Client Hints**, а также режим их автоматическоро разрешения при выполнении запросов.

### 🎨 Changed
- Модуль `Methods` переименован в `Functions`.
#### Functions.System
- Функция `Clear()` теперь использует ANSI-коды вместо вызова системных утилит.
#### WebRequestor
- Заголовки внутри `WebConfig` теперь всегда хранятся в нижнем регистре.
- Метод `remove_header()` теперь может быть настроен для игнорирования попытки удаления несуществующего заголовка.
- Для генерации заголовка _User-Agent_ и **Client Hints** применена библиотека [ua-generator](https://github.com/iamdual/ua-generator).
- Код 404 удалён из считаемых результатом успешного выполнения запроса.

### 🐛 Fixed
#### Validators
- Невозможно импортировать исключения модуля `Validators`.
#### WebRequestor
- Установка целочисленных значений в заголовок запроса приводила к сбою.

### 🔒️ Security
- Заменены устаревшие вызовы `os.system()` на `subprocess.run()`.

## [0.28.5] - 2026-07-22

### ✨ Added
- Для `Methods.System` и `Methods.Decorators` теперь поставляется документация.

### 🎨 Changed
- Модуль `Validators` вынесен в корень и более не привязан к `CLI`.