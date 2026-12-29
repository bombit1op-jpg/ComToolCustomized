# ComToolCustomized — что изменено и как пользоваться

База: **COMTool 3.4.1** (чистый sdist `comtool-3.4.1.tar.gz` с PyPI, LGPL-3.0, автор оригинала Neucrack / Neutree).
Сюда перенесены **все** локальные доработки, которые раньше жили только в `site-packages` (по проверке хэшей `COMTool-3.4.1.dist-info/RECORD` отличались ровно 5 файлов).

## Изменённые файлы

### `COMTool/plugins/terminal.py`
- **Мышь по протоколу SGR (`1000`/`1002`/`1003` + `1006`)**: нажатие (`M`), отпускание (`m`), перетаскивание (`32+btn`) отправляются в UART вместо выделения текста, когда программа на устройстве включила mouse reporting. Клик сразу ставит фокус виджету (`setFocus()`).
- **Колесо мыши в режиме mouse reporting**: отправляет SGR-события `btn=64` (вверх) / `btn=65` (вниз) с учётом числа щелчков (`angleDelta/120`, 1..8). Когда mouse reporting выключен — колесо работает как обычный скроллбуфер.
- **Координаты курсора мыши без сдвига строк**: `HistoryScreen.prev_page` и `HistoryScreen.next_page` заменены на no-op, поэтому колесо/скроллбар не переключают страницу истории pyte и номера строк не «уплывают» (иначе клик по пункту меню попадает не в ту строку). Координаты считаются через `_mouse_sgr_coords` с ограничением 1..columns / 1..rows.
- **Цвета ANSI (`_resolve_color`, `get_pen`, `get_brush`)**: поддержка ярких цветов (`brightred` и т.д.) и HEX-строк, кэш кистей/пенов по ключу `(тип, keyword, color_name)` (раньше `bg`/`fg` пересекались с именами цветов в одном словаре).
- **Скрытый курсор терминала**: `paint_cursor` сразу возвращает (`return`), чтобы блочный курсор Qt не закрашивал символ в углу экрана при ANSI-рендере.

### `COMTool/main2.py`, `COMTool/plugins/dbg.py`, `COMTool/plugins/graph_widgets.py`, `COMTool/plugins/protocol.py`
- Иконки `qtawesome` переведены со старых имён Font Awesome 4 (`fa.circle`, `fa.plus`, `fa.send`, `fa.close`, `fa.circle-o`, `fa.minus`, `fa.edit`) на актуальные FA5 (`fa5s.circle`, `fa5s.plus`, `fa5s.paper-plane`, `fa5s.times`, `fa5s.minus`, `fa5s.edit`). Без этого в свежих версиях `qtawesome` пропадают иконки кнопок.

## Готовый патч
`patches/comtool-3.4.1-custom.patch` — объединённый diff всех 5 файлов относительно чистого `comtool==3.4.1` (sdist).

Применить к чистому исходнику:
```bash
git apply patches/comtool-3.4.1-custom.patch
```

## Как запускать (без site-packages)

Самый надёжный способ — запуск напрямую из этого репозитория (установленный через pip `comtool` не трогается и не может затереть правки):

```powershell
# один раз поставить зависимости (если ещё не стоят)
python -m pip install -r requirements.txt

# запуск
python run_comtool.py
```

Либо установить этот репозиторий как пакет в editable-режиме (тогда `comtool.exe` будет ссылаться на этот код):

```powershell
python -m pip install --no-deps -e .
```

## Как перенести правки в уже установленный pip-пакет

Если нужно продолжать запускать старый `comtool.exe`:

```powershell
python tools/install_to_sitepackages.py
```

Скрипт копирует 5 файлов в `site-packages/COMTool/` и сохраняет резервные копии оригиналов в `site-packages/COMTool_backup_before_custom/`.

**Важно:**
- После любого изменения `terminal.py` нужно **полностью закрыть все окна и процессы `comtool.exe` / `pythonw.exe`**, иначе загружена останется старая копия модуля.
- Обычный `pip install --upgrade comtool` / `pip install --force-reinstall comtool` перезаписывает `site-packages` и стирает правки. Держи этот репозиторий источником правды.
