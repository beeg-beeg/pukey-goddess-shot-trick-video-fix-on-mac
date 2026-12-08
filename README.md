# Pukey Goddess Shot Trick — исправление роликов на macOS

Исправление чёрных кат-сцен в Steam-версии игры (App ID 4150720). Проверено на Apple Silicon с NotProton 1.2.9 и **CrossOver Preview 27.0.0.41073, Rosetta**. Для установки нужны готовый [winegstreamer.dll](bin/winegstreamer.dll) и одна настройка из [Engine.ini](Engine.ini).

## Установка

1. Один раз запустите игру через указанный раннер, затем выйдите.
2. В Finder нажмите **⌘⇧G** и откройте папку раннера этой игры:

   ```text
   ~/Library/Application Support/notproton/launchers/4150720/runner/lib/wine/x86_64-windows/
   ```

3. Сверьте SHA-256 исходного DLL командой `shasum -a 256 winegstreamer.dll` в этой папке. Ожидается `3e3111eff789e5c9aea2b84e896781aa73010c0ac85ad78ccb2ea4470736030`. Если сумма другая, остановитесь. Если она совпадает с суммой исправленного файла ниже, DLL уже заменён. Сохраните исходный файл под именем `winegstreamer.dll.original` и скопируйте исправленный DLL на его место.
4. Откройте каталог настроек игры в Finder:

   ```text
   ~/Library/Application Support/Steam/steamapps/compatdata/4150720/pfx/drive_c/users/steamuser/AppData/Local/PUKEY_GODDESS_SHOT_TRICK/Saved/Config/Windows/
   ```

   Если префикс находится в другой библиотеке Steam, начните с её папки `steamapps`. Создайте `Engine.ini` или добавьте в существующий раздел `[ConsoleVariables]` строку `Electra.Win.H264UseOldOutputPath=1`. Если раздела ещё нет, добавьте его вместе со строкой.
5. Запустите игру из Steam. Чтобы откатить изменения, верните исходный DLL и уберите добавленную настройку. NotProton может заменить DLL при пересоздании раннера.

## Проверка и воспроизведение патча

SHA-256 готового DLL:

```text
39c01ef5a5b2d8eda586b083e975a41d9a3631f9e184ff78ccb2ea4470736030
```

[patch.py](patch.py) восстанавливает побайтно тот же файл из проверенного оригинала. Путь вывода должен указывать на новый файл.

```sh
python3 patch.py /path/to/stock/winegstreamer.dll ./winegstreamer.dll
```

Патч открывает NV12 для H.264, отключает у декодера атрибуты Direct3D и убирает дополнительное выравнивание плоскостей кадра. Настройка Electra направляет кадры через буфер в оперативной памяти. После перезапуска журнал декодера показал выдачу кадров, а воспроизведение в игре было подтверждено визуально. См. [разбор аналогичного исправления для Atomic Heart](https://github.com/meschc/atomic-heart-crossover-white-screen-fix) и [описание настройки Electra](https://macgamefix.app/games/mortal-shell-2).

## Происхождение DLL

Это модифицированная 8 декабря 2026 г. сборка компонента Wine GStreamer из CrossOver Preview 41073 (Wine 11.17, x86-64). Wine распространяется по [LGPL 2.1 или более поздней версии](COPYING.LIB). Идентификатор архива исходников CodeWeavers — `crossover-sources-20261015.tar.gz`. Точная версия архива доступна через [раздел CrossOver Preview](https://www.codeweavers.com/preview/download) или по запросу в CodeWeavers. Репозиторий предназначен для личного использования. Перед публичным распространением бинарника подготовьте доступную получателям копию соответствующих исходников вместе с изменениями.
