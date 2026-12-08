# Pukey Goddess Shot Trick — исправление роликов на macOS

[English](README.en.md)

Исправление чёрных кат-сцен в Steam-версии игры (App ID 4150720) для Apple Silicon, NotProton 1.2.9 и **CrossOver Preview 27.0.0.41073**. Выберите DLL для своего раннера. [Настройка Engine.ini](Engine.ini) одинакова для обеих версий.

| Раннер | Готовая DLL | Папка внутри раннера |
| --- | --- | --- |
| **FEX** | [winegstreamer.dll (ARM64X)](bin/fex/winegstreamer.dll) | `aarch64-windows/` |
| Rosetta | [winegstreamer.dll (x86-64)](bin/winegstreamer.dll) | `x86_64-windows/` |

## Установка

1. Один раз запустите игру через выбранный раннер, затем выйдите.
2. В Finder нажмите **⌘⇧G**, откройте папку ниже и перейдите в подпапку из таблицы.

   ```text
   ~/Library/Application Support/notproton/launchers/4150720/runner/lib/wine/
   ```

3. В этой подпапке выполните `shasum -a 256 winegstreamer.dll` и сравните результат с суммой оригинала для своего раннера. Если результат совпадает с суммой исправленного файла, патч уже установлен. При любой другой сумме остановитесь. Сохраните оригинал под именем `winegstreamer.dll.original` и скопируйте исправленный DLL на его место.
4. Откройте каталог настроек игры в Finder.

   ```text
   ~/Library/Application Support/Steam/steamapps/compatdata/4150720/pfx/drive_c/users/steamuser/AppData/Local/PUKEY_GODDESS_SHOT_TRICK/Saved/Config/Windows/
   ```

   Если префикс находится в другой библиотеке Steam, начните с её папки `steamapps`. Создайте `Engine.ini` или добавьте строку `Electra.Win.H264UseOldOutputPath=1` в существующий раздел `[ConsoleVariables]`. Если раздела ещё нет, добавьте его вместе со строкой.
5. Запустите игру из Steam. Чтобы откатить изменения, верните исходный DLL и уберите добавленную настройку. После пересоздания раннера или префикса NotProton может потребоваться снова применить исправление.

## Контрольные суммы SHA-256

| Раннер | Оригинал 41073 | Исправленный DLL |
| --- | --- | --- |
| FEX | `13034832af120cfa0a6d775ea7b77a8777e4de548ac4a391470830e4e29ad75f` | `709ff0b9ef5820a71534c2c34dc5c16d492d753e6864098dc0e7f0c340e4e2b3` |
| Rosetta | `3e3111eff789e5c9aea2b84e896781aa73010c0ac85ad78da47ebfdc2a317fff` | `39c01ef5a5b2d8eda586b083e975a41d9a3631f9e184ff78ccb2ea4470736030` |

[patch.py](patch.py) определяет раннер по хешу оригинала и создаёт файл, побайтно совпадающий с готовым DLL. Путь вывода должен указывать на новый файл.

```sh
python3 patch.py /path/to/stock/winegstreamer.dll ./winegstreamer.dll
```

## Что проверено

Патч открывает NV12 для H.264, отключает у декодера атрибуты Direct3D и убирает дополнительное выравнивание плоскостей кадра. Настройка Electra направляет кадры через буфер в оперативной памяти. См. [разбор аналогичного исправления для Atomic Heart](https://github.com/meschc/atomic-heart-crossover-white-screen-fix) и [описание настройки Electra](https://macgamefix.app/games/mortal-shell-2).

- **FEX.** Игра запустилась с ARM64X DLL. Журнал подтвердил выдачу кадров NV12 в 2560×1440. Изображение в окне игры отдельно не проверялось.
- **Rosetta.** Журнал подтвердил выдачу кадров. Воспроизведение в игре подтверждено визуально.

## Происхождение DLL

Это модифицированные 8 декабря 2026 г. сборки компонента Wine GStreamer из CrossOver Preview 41073 (Wine 11.17). Wine распространяется по [LGPL 2.1 или более поздней версии](COPYING.LIB). Идентификатор архива исходников CodeWeavers — `crossover-sources-20261015.tar.gz`. Точная версия архива доступна через [раздел CrossOver Preview](https://www.codeweavers.com/preview/download) или по запросу в CodeWeavers. Репозиторий предназначен для личного использования. Перед публичным распространением бинарника подготовьте доступную получателям копию соответствующих исходников вместе с изменениями.
