# mainshortcuts2
## 2.11.0 (77)
### Добавлено:
- Метод `.ex.aiohttp_ex.web.Application.run_sock`
- Метод `.ex.aiohttp_ex.web.Application.run_unix`
- Подмодуль `.ms2sign`
## 2.10.3 (76)
### Добавлено:
- Класс `.types.LRUDictWithRefresh
- Класс `.types.LRUDict`
- Метод `.ex.sqlite_ex.Connection.select_count`
- Метод `.ex.sqlite_ex.Cursor.select_count`
- Скрипт `ms2-random`
## 2.10.2 (75)
### Добавлено:
- Скрипт `ms2sign`
## 2.10.1 (74)
### Исправлено:
- hotfix
## 2.10.0 (73)
### Добавлено:
- Метод `.java_ext.InfoDict.latest_offline_version`
- Метод `.java_ext.InfoDict.latest_online_version`
- Подмодуль `.java_launch`
### Изменено:
- Использование нового лаунчера в скрипте `ms2-hash_java`
## 2.9.3 (72)
### Добавлено:
- Константа `.ms2dat1.inst_compressed`
- Константа `.ms2dat1.inst_fastest`
- Метод `.ex.pathlib_ex.Path.write_bytes_direct`
- Метод `.ex.pathlib_ex.Path.write_text_direct`
## 2.9.2 (71)
### Исправлено:
- Подклассы в `.sql`
- Создание сессии в `.api.base`
## 2.9.1 (70)
### Добавлено:
- Атрибут `.api.base.OfflineObjectBase._set_by_annotations`
### Исправлено:
- Функция `.ex.sqlite_ex.make_select_sql`
### Удалено:
- Класс `.api.base.Base`
## 2.9.0 (69)
### Добавлено:
- Подмодуль `.ms2dat1crypto`
- Скрипт `micro-json`
## 2.8.9 (68)
### Исправлено:
- Первое сообщение в `.utils.SimpleLogger`
- Хеширование в `.ms2dat1`
## 2.8.8 (67)
### Добавлено:
- ID этой версии идиотский
### Исправлено:
- Определение `.advanced.PlatformInfo.is_linux` под Android
## 2.8.7 (66)
### Исправлено:
- Очепятка в `.ex.pathlib_ex`
## 2.8.6 (65)
### Добавлено:
- Метод `.ex.pathlib_ex.Path.compress_bz2`
- Метод `.ex.pathlib_ex.Path.compress_gzip`
- Метод `.ex.pathlib_ex.Path.compress_lzma`
- Метод `.ex.pathlib_ex.Path.compress_zstd`
- Метод `.ex.pathlib_ex.Path.copy_to_io`
- Метод `.ex.pathlib_ex.Path.generate_ms2hash`
- Метод `.ex.pathlib_ex.Path.hash_multi`
- Метод `.ex.pathlib_ex.Path.hash`
- Поддержка загрузки библиотек с Maven в `.java_ext`
### Изменено:
- Методы `.path.Path.hash` и `..multi_hash` заменены на алиасы для `.ex.pathlib_ex.Path`
### Исправлено:
- Метод `.ex.pathlib_ex.Path.read_ms2dat` теперь даёт результат
## 2.8.5 (64)
### Добавлено:
- Алиас `.utils.gen_uuid`
- Класс `.advanced.SimpleBcrypt`
- Функция `.str.join_list`
- Функция `.utils.short_b64decode`
- Функция `.utils.short_b64encode`
- Функция `.utils.short_urlsafe_b64decode`
- Функция `.utils.short_urlsafe_b64encode`
- Функция `.utils.uuid2bytes`
- Функция `.utils.uuid2obj`
- Функция `.utils.uuid2str`
### Исправлено:
- Выбор формата ответа в `.ex.aiohttp_ex.web.ApiResult`
## 2.8.4 (63)
### Добавлено:
- Метод `.ex.pathlib_ex.Path.read_ms2dat`
- Метод `.ex.pathlib_ex.Path.samestat`
- Метод `.ex.pathlib_ex.Path.write_ms2dat_v1`
- Метод `.ex.pathlib_ex.Path.write_ms2dat`
- Метод `MS2Dat1.write_file` теперь использует атомарную перезапись
### Изменено:
- Метод `.ex.pathlib_ex.Path.samefile` теперь сравнивает путь к файлу
### Исправлено:
- Метод `.ex.pathlib_ex.Path.write_bytes` теперь удаляет временный файл при ошибке
- Метод `.ex.pathlib_ex.Path.write_text` теперь удаляет временный файл при ошибке
- Правильно указана аннотация в `.ex.pathlib_ex.Path.size()`
## 2.8.3 (62)
### Изменено:
- Релизы больше не хранятся в самом репозитории
- Формат хранения журналов изменений в репозитории
### Исправлено:
- Генерация UUID в SQL подмодулях
## 2.8.2 (61)
### Исправлено:
- Исправление бага в `.sql.sqlite`
## 2.8.1 (60)
### Добавлено:
- Метод `.ex.pathlib_ex.Path.list_relative`
- Метод `.ex.pathlib_ex.Path.walk_relative`
- Подмодуль `.sql.mysql`
### Изменено:
- Обновления и оптимизации подмодуля `.sql.postgresql`
- Обновления и оптимизации подмодуля `.sql.sqlite`
## 2.8.0 (59)
### Добавлено:
- Класс `.ex.aiohttp_ex.web.ApiError`
- Класс `.ex.aiohttp_ex.web.ApiResult`
- Класс `.utils.AsyncSignal`
- Класс `.utils.Filter`
- Класс `.utils.SyncSignal`
- Подмодуль `.ms2dat1`
- Функция `.utils.create_filter`
## 2.7.4 (58)
### Добавлено:
- Класс `.types.BitsTuple`
- Скрипт `ms2-hash_java`
- Функция `.utils.int2bytes`
- Функция `.utils.int_size_signed`
- Функция `.utils.int_size_unsigned`
## 2.7.3 (57)
### Добавлено:
- Метод `.api.github.Client.release_assets.list_iter`
- Метод `.api.github.Client.releases.list_iter`
- Метод `.api.github.Release.iter_online_assets`
- Метод `.api.github.ReleaseAsset.download`
- Подмодуль `.ex.urlparse_ex`
- Подмодуль `.java_ext`
- Свойство `.api.github.Release.asset_names`
- Свойство `.api.github.Release.assets_by_name`
## 2.7.2 (56)
### Добавлено:
- Класс `.term.Choice`
- Подмодуль `.api.github`
- Функция `.utils.guess_checksum_alg`
- Функция `.utils.parse_shaXsums_bytes`
- Функция `.utils.parse_shaXsums_hex`
### Изменено:
- Подмодуль `.ex.aiohttp_ex.web` можно запускать как HTTP сервер для отладки
- Подмодуль `.ex.aiohttp_ex` переименован на `.ex.aiohttp_ex.web`
## 2.7.1 (55)
### Добавлено:
- Подмодуль `.ex.aiohttp_ex`
## 2.7.0 (54)
### Добавлено:
- Класс `.advanced.NetBroadcastSenderMultiIPv4`
- Класс `.sql._sql_base.UuidObjectBase`
- Класс `.term.ColorFormatter`
- Подмодули `.ex.*_ex`
- Свойство `.path.Path.pathlib_path`
- Функция `.special_chars.clock_emoji`
- Функция `.special_chars.replace2emoji`
- Функция `.special_chars.upper_time_seconds`
- Функция `.special_chars.upper_time`
- Функция `.utils.iter_caller_modules`
## 2.6.5 (53)
### Исправлено:
- Ошибка в `.path.Path.type`
## 2.6.4 (52)
### Добавлено:
- Класс `.advanced.NetBroadcastReceiver`
- Класс `.advanced.NetBroadcastSender`
- Класс `.types.BoolFlag`
- Класс `.types.CountFlag`
- Класс `.types.ThreadsFlag`
- Метод `.path.Path.hash_b85`
- Метод `.path.Path.multi_hash_b85`
- Метод `.path.Path.same_file`
- Метод `.path.Path.to_pathlib`
- Скрипт `which_real`
- Функция `.list.split_evenly_iter`
- Функция `.list.split_evenly`
- Функция `.list.split_fixed_iter`
- Функция `.list.split_fixed`
- Функция `.utils.sleep`
- Функция `.utils.which_real`
### Исправлено:
- Немного исправлений в `.path.Path`
- Создание ссылки в папке скриптом `ms2-ln`
### Удалено:
- Алиас `.path.Path.cp`
- Алиас `.path.Path.ln`
- Алиас `.path.Path.mv`
- Алиас `.path.Path.rm`
- Алиас `.path.Path.rn`
## 2.6.3 (51)
### Исправлено:
- Ошибка в `.path.Path.type`
## 2.6.2 (50)
### Добавлено:
- Класс `.api.base.BaseClient` теперь может принимать cookie
- Класс `.api.base.OfflineObjectBase`
- Класс `.dir.TempDir` теперь может не принимать путь к папке (будет создан автоматически)
- Метод `.api.webdav.WebDAVClient.copy`
- Метод `.api.webdav.WebDAVClient.move`
- Метод `.api.webdav.WebDAVClient.rename`
- Метод `.api.webdav.WebDAVClient.upload_io`
### Исправлено:
- Класс `.api.base.ObjectBase` теперь может принимать другой объект вместо клиента
- Оптимизация подмодуля `.api.base`
- Оптимизация подмодуля `.dir`
- Оптимизация подмодуля `.file`
- Оптимизация подмодуля `.path`
- Свойство `.path.Path.realpath`
- Свойство `.path.Path.split`
## 2.6.1 (49)
### Добавлено:
- Класс `.utils.DirLogger`
- Класс `.utils.SimpleLogger`
- Класс `.utils.TempFlag`
- Константа `.path.Path.TYPE_DIR`
- Константа `.path.Path.TYPE_FILE`
### Изменено:
- `.dir.list_iter` может принимать строковый аргумент `exts` (список расширений, разделённых запятой)
### Исправлено:
- `.dir.list_iter` при указании `exts` теперь игнорирует папки
## 2.6.0 (48)
### Добавлено:
- Класс `.win.RegExplorer`
- Класс `.win.RegFastLocations`
- Класс `.win.RegFolderAuto`
- Класс `.win.RegFolderJson`
- Класс `.win.RegFolder`
- Класс `.win.utils`
- Константа `.win.ENV_SYSTEM64`
- Константа `.win.ENV_SYSTEM`
- Константа `.win.ENV_USER`
- Константа `.win.REG_LOC_BY_NAME`
- Константа `.win.REG_LOC_BY_NUM`
- Подмодуль `.linux`
- Свойство `.advanced.PlatformInfo.user_desktop_dir`
- Свойство `.advanced.PlatformLinux.system_hosts_file`
- Свойство `.advanced.PlatformWindows.system_hosts_file`
- Функция `.win.reg_loc2path`
- Функция `.win.reg_path2loc`
- Функция `.win.reg_prep_path`
## 2.5.9 (47)
### Добавлено:
- Метод `.utils.MultiContext.add_obj`
### Исправлено:
- Метод `.utils.MultiContext.__enter__`
## 2.5.8 (46)
### Исправлено:
- Ещё фатальная ошибка. Я вообще программист?
## 2.5.7 (45)
### Исправлено:
- Фатальная ошибка при импорте
## 2.5.6 (44)
### Добавлено:
- Добавлена проверка наличия обновлений (отключается в конфиге или environ `MS2_NO_UPDATE`)
- Метод `.cfg.save_if_need`
- Метод `.cfg.setdefault`
- Переменная `.cfg.need_save`
- Поддержка асинхронных функций в `.utils.main_func`
- Создание папки в методе `.cfg.save`
### Исправлено:
- Метод `.advanced.FileDownloader.add_handler`
## 2.5.5 (43)
### Исправлено:
- Получение папок в `.advanced.PlatformTermux`
## 2.5.4 (42)
### Исправлено:
- Ошибка в классе `.advanced.PlatformInfo`
## 2.5.3 (41)
### Добавлено:
- Декоратор `.utils.generator2list`
- Класс `.advanced.PlatformInfo`
- Класс `.advanced.PlatformLinux`
- Класс `.advanced.PlatformMacOS`
- Класс `.advanced.PlatformTermux`
- Класс `.advanced.PlatformWindows`
- Класс `.advanced._Platform`
- Класс `.api.base.CacheStorage`
- Метод `.path.Path.hash_hex`
- Метод `.path.Path.hash`
- Метод `.path.Path.list_dir_iter`
- Метод `.path.Path.multi_hash_hex`
- Метод `.path.Path.multi_hash`
- Метод `.path.Path.open_file`
- Переменная `.api.base.BaseClient.cache`
- Функция `.advanced.get_platform`
- Функция `.utils.mini_log`
- Функция `.utils.print_stderr`
- Функция `.utils.setattr_if_not_exists`
- Функция/декоратор `.utils.call`
## 2.5.2 (40)
### Добавлено:
- Аргумент `resume` для метода `.advanced.FileDownloader.download2file`
- Класс `.utils.MultiContext`
- Метод `.advanced.FileDownloader.download2func`
- Метод `.advanced.FileDownloader.download2null`
- Метод `.advanced.FileDownloader.h_hash`
- Метод `.advanced.FileDownloader.h_progressbar`
- Функция `.utils.http_check_range_support`
## 2.5.1 (39)
### Исправлено:
- Фатальная ошибка отступа в новых свойствах
## 2.5.0 (38)
### Добавлено:
- Класс `.advanced.FileDownloader` (не проверен)
- Подмодуль `.ms2app` (не проверен)
- Подмодуль `.ms2hash`
- Подмодуль `.sql`, импортируется вручную
- Свойства `.now_dt`, `.now`, `.utcnow_dt` и `.utcnow`
- Скрипт `ms2-app` (не проверен)
## 2.4.14 (37)
### Добавлено:
- Декоратор `.utils.OnlyOneInstance.wrap_func`
- Класс `.ObjectBase`
- Класс `.api.base.ObjectBase`
- Функция `.utils.add2pythonpath`
- Функция `.utils.auto_install_modules`
- Функция `.utils.check_modules`
- Функция `.utils.run_pip`
## 2.4.13 (36)
### Исправлено:
- Фильтр в функции `.dir.list_iter`
- Фильтр в функции `.dir.recursive_list_iter`
## 2.4.12 (35)
### Исправлено:
- Рекурсивный вызов функции `.dir.list`
## 2.4.11 (34)
### Добавлено:
- Метод `.path.Path.__lt__`
- Метод `.path.Path.list_dir`
- Метод `.path.Path.to_dict`
- Метод `.proc.Popen.force_wait`
- Метод `.proc.Popen.wait_on_bg`
- Функция `.dir.list_iter`
- Функция `.dir.recursive_list_iter`
- Функция `.dir.recursive_list`
## 2.4.10 (33)
### Добавлено:
- Класс `.path.Stat`
- Скрипт `ms2-ln`
- Функция `.utils.fassert`
### Изменено:
- Декоратор `.utils.main_func` теперь обрабатывает KeyboardInterrupt
### Исправлено:
- Скрипты `ms2-hash_gen` и `ms2-hash_check` больше не пытаются открыть папку как файл
## 2.4.9 (32)
### Добавлено:
- Декоратор `.utils.main_func`
- Класс `.utils.decorators`
- Константа `.api.base.USER_AGENTS`
- Функция `.utils.restore_deprecated`
## 2.4.8 (31)
### Добавлено:
- Функция `.utils.is_instance_of_all`
- Функция `.utils.is_instance_of_one`
### Исправлено:
- Поломка скрипта `nano-json`
- Создание хеша для хеша в скрипте `ms2-hash_gen`
## 2.4.7 (30)
### Добавлено:
- Аргумент `--force` в скрипте `ms2-hash_gen`
- Класс `.win.LnkFile`
- Функция `.path.readlink`
### Исправлено:
- Исправлена запись файлов, которые являются ссылками
## 2.4.6 (29)
### Добавлено:
- Аргумент `cb_end` у функции `.utils.async_download_file`
- Аргумент `cb_end` у функции `.utils.sync_download_file`
- Аргумент `cb_progress` у функции `.utils.async_download_file`
- Аргумент `cb_progress` у функции `.utils.sync_download_file`
- Аргумент `cb_start` у функции `.utils.async_download_file`
- Аргумент `cb_start` у функции `.utils.sync_download_file`
- Аргумент `format` у функции `.utils.uuid`
- Класс `.api.base.BasicAuthClient`
- Класс `.api.webdav.WebDAVClient`
### Изменено:
- `.api.base.Base` переименован в `BaseClient` (старое название всё ещё доступно)
## 2.4.5 (28)
### Добавлено:
- Аргумент `session` у функции `.utils.sync_request`
- Свойство `time` у класса `.utils.MiddlewareBase`
- Функция `.term.countful_countdown`
- Функция `.term.iter_line`
- Функция `.term.patch_shell`
- Функция `.term.set_displayhook`
- Функция `.utils.disable_warnings`
## 2.4.4 (27)
### Добавлено:
- Аргумент `use_env` у функции `.utils.shebang_code`
- Декоратор `.utils.handle_exception`
- Класс `.advanced.CodeModule`
- Класс `.types.AutoaddDict`
## 2.4.3 (26)
### Добавлено:
- Аргумент `--sort` в скрипте `nano-json`
- Класс `.types.Color`
- Класс `.types.DotDict`
- Константа `.types.COLORS`
## 2.4.2 (25)
### Добавлено:
- Декоратор `.advanced.MultiLang.add_cache_builder`
- Класс `.advanced.DictScriptAction`
- Класс `.advanced.DictScriptRunner`
- Класс `.advanced.DictScriptVariable`
- Функция `.file.compare`
## 2.4.1 (24)
### Исправлено:
- Забыл поставить скобку в `__main__.py`
## 2.4.0 (23)
### Добавлено:
- Аргумент `-b` | `--bar` в скрипте `ms2-hash_check`
- Аргумент `-b` | `--bar` в скрипте `ms2-hash_gen`
- Аргументы `--encoding` и `--no-escape` в скрипте `nano-json`
- Подмодуль `.any2json`
## 2.3.3 (22)
### Исправлено:
- Забыл двоеточие поставить в `__main__.py`
## 2.3.2 (21)
### Исправлено:
- Глупая ошибка в скрипте `nano-json`
- Скрипт `ms2-hash_check`
- Скрипт `ms2-hash_gen`
## 2.3.1 (20)
### Добавлено:
- Аргумент `use_tmp_file` у функции `.file.save`
- Аргумент `use_tmp_file` у функции `.file.write`
- Атрибут `.use_tmp_file`
- Класс `.json.JsonFile`
- Константа `.json.MODES`
- Скрипт `nano-json`
- Скрипт `nginx-reload`
- Скрипт `nginx-restart`
- Функция `.utils.check_programs`
### Изменено:
- Поведение при аргументе `mode='print'` в `.json.encode`
## 2.3.0 (19)
### Добавлено:
- Метод `.path.Path.__fspath__`
- Подмодуль `.api`, импортируется вручную
- Функция `.term.set_title`
- Функция `.utils.get_self_module`
- Функция `.utils.multi_and`
- Функция `.utils.multi_or`
### Исправлено:
- Выход в `.utils.OnlyOneInstance` на других ОС
- Проверка в `.utils.OnlyOneInstance` на Windows
## 2.2.4 (18)
### Исправлено:
- Инициализация `.utils.OnlyOneInstance`
- Фильтрация расширений в `.dir.list`
## 2.2.3 (17)
### Добавлено:
- Аргумент `use_cache` в `.path.Path`
- Класс `.types.Action`
- Класс `.utils.OnlyOneInstance`
- Функция `.utils.remove_ANSI`
### Исправлено:
- Определение типа в `.cfg`
## 2.2.2 (16)
### Исправлено:
- Атрибут `.MAIN_DIR`
## 2.2.1 (15)
### Исправлено:
- Исправлено создание логгера при импорте ядра
## 2.2.0 (14)
### Добавлено:
- Атрибут `.MAIN_DIR`
- Атрибут `.MAIN_FILE`
- Подмодуль `.advanced`
- Подмодуль `.regex`
- Подмодуль `.special_chars`
- Функция `.utils.shebang_code`
- Функция `.utils.shebang_file`
### Изменено:
- Добавлено значение по умолчанию `ensure_ascii = False` в `.json.print`
## 2.1.3 (13)
### Добавлено:
- Класс `.path.TempFiles`
- Скрипт `ms2-import_example`
### Изменено:
- Свойство `.path.cwd` переделано в функцию
### Исправлено:
- `.path.Path.__init__` теперь преобразует путь к файлу в абсолютный
- Автоматическое определение типа в `.cfg`
## 2.1.2 (12)
### Добавлено:
- Аргумент `mkdir` у функции `.file.save`
- Аргумент `mkdir` у функции `.file.write`
- Аргумент `mkdir` у функции `.path.copy`
- Аргумент `mkdir` у функции `.path.link`
- Аргумент `mkdir` у функции `.path.move`
- Класс `.dir.TempDir`
## 2.1.1 (11)
### Добавлено:
- Функция `.term.disable_colors`
- Функция `.term.enable_colors`
- Функция `.win.hide_file`
- Функция `.win.unhide_file`
### Изменено:
- Добавлен аргумент `save_if_edited` к методу `.cfg.dload`
- Добавлен аргумент `save_if_edited` к методу `.cfg.fill_defaults`
## 2.1.0 (10)
### Добавлено:
- Подмодуль `.types`
## 2.0.9 (9)
### Исправлено:
- Функция `.dir.list`
## 2.0.8 (8)
### Исправлено:
- Функция `.dir.list`
## 2.0.7 (7)
### Исправлено:
- Функция `.dir.list`
## 2.0.6 (6)
### Добавлено:
- Документация на множество функций и методов
- Константа `.credits`
- Константа `.version`
- Метод `.cfg.get`
### Исправлено:
- Метод `.cfg.dload`
- Функция `.win.read_lnk`
- Функция `.win.write_lnk`
## 2.0.5 (5)
### Исправлено:
- Исправлена функция `.json.rewrite`
- Исправлена функция `.json.write`
## 2.0.4 (4)
### Изменено:
- Добавлен аргумент `follow` к методу `.path.Path.copy`
- Добавлен аргумент `follow` к методу `.path.Path.link`
- Добавлен аргумент `follow` к методу `.path.Path.move`
- Добавлен аргумент `follow` к методу `.path.Path.rename`
- Функция `.path.copy` возвращает путь назначения
- Функция `.path.link` возвращает путь назначения
- Функция `.path.move` возвращает путь назначения
- Функция `.path.rename` возвращает путь назначения
### Исправлено:
- Исправлен метод `.path.Path.in_dir`
- Исправлена функция `.json.write`
## 2.0.3 (3)
### Исправлено:
- Теперь нет проблем с импортом
## 2.0.2 (2)
### Исправлено:
- Исправлены (вроде) проблемы с импортом подмодулей
## 2.0.1 (1)
### Исправлено:
- Исправлена ошибка `TypeError: expected str, bytes or os.PathLike object, not NoneType` при импорте
## 2.0.0 (0)
### Добавлено:
- Создание модуля на основе `MainShortcuts`
