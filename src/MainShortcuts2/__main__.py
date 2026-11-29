import argparse
import base64
import os
import sys
from MainShortcuts2 import ms
log = ms.utils.mini_log


def _resolv_target_path(src: str, dst: str):
  if os.path.isdir(dst):
    name = os.path.basename(src)
    return os.path.join(dst, name)
  return dst


def import_example():
  argp = argparse.ArgumentParser("ms2-import_example", description="код для импорта MainShortcuts2")
  argp.parse_args()
  print("from MainShortcuts2 import ms")


def _edit_json_argp(name: str):
  argp = argparse.ArgumentParser(f"{name}-json")
  argp.add_argument("-e", "--encoding", default="utf-8", help="кодировка файлов")
  argp.add_argument("-i", "--indent", default=2, type=int, help="кол-во пробелов для отступа")
  argp.add_argument("-m", "--mode", choices=ms.json.MODES_ALL, default="p", help="режим сохранения редактирования")
  argp.add_argument("-s", "--sort", action="store_true", help="сортировать ключи словаря")
  argp.add_argument("-u", "--no-escape", action="store_false", help="не использовать Unicode Escape")
  argp.add_argument("files", nargs="+", help="пути к файлам JSON")
  argp.description = f"форматирование JSON файлов и редактирование в {name}"
  return argp


def _edit_json(args, editor_args: list[str]):
  import subprocess
  editor_args.extend(args.files)
  write_kw = {"ensure_ascii": False, "mode": "print"}
  write_kw["encoding"] = args.encoding
  write_kw["indent"] = args.indent
  write_kw["sort_keys"] = args.sort
  for i in args.files:
    try:
      data = ms.json.read(i, encoding=args.encoding)
      ms.json.write(i, data, **write_kw)
    except Exception as exc:
      print(exc, file=sys.stderr)
  subprocess.run(editor_args)
  write_kw["ensure_ascii"] = args.no_escape
  write_kw["indent"] = None if args.mode in ms.json.MODES_COMPRESS else args.indent
  write_kw["mode"] = args.mode
  for i in args.files:
    try:
      data = ms.json.read(i, encoding=args.encoding)
      ms.json.write(i, data, **write_kw)
    except Exception as exc:
      print(exc, file=sys.stderr)


def nano_json(args=None):
  ms.utils.check_programs("nano")
  if args is None:
    argp = _edit_json_argp("nano")
    argp.add_argument("--nano-help", action="store_true", help="показать помощь nano")
    argp.add_argument("-f", "--rcfile", help="использовать только этот файл для настройки nano")
    args = argp.parse_args()
  if args.nano_help:
    import subprocess
    return subprocess.run(["nano", "--help"])
  editor_args = ["nano"]
  if args.rcfile:
    editor_args.extend(["--rcfile", args.rcfile])
  _edit_json(args, editor_args)


def micro_json(args=None):
  ms.utils.check_programs("micro")
  if args is None:
    argp = _edit_json_argp("micro")
    args = argp.parse_args()
  _edit_json(args, ["micro"])


def _check_nginx() -> int:
  import subprocess
  with subprocess.Popen(["nginx", "-t"], stderr=subprocess.PIPE) as p:
    code = p.wait()
    if code != 0:
      sys.stderr.buffer.write(p.stderr.read())
  return code


def nginx_reload():
  ms.utils.check_programs("nginx")
  import subprocess
  argp = argparse.ArgumentParser("nginx-reload", description="проверка конфига и перезагрузка Nginx")
  argp.parse_args()
  code = _check_nginx()
  if code != 0:
    sys.exit(code)
  sys.exit(subprocess.call(["nginx", "-s", "reload"]))


def nginx_restart():
  ms.utils.check_programs("nginx", "systemctl")
  import subprocess
  argp = argparse.ArgumentParser("nginx-reload", description="проверка конфига и перезапуск Nginx через systemctl")
  argp.parse_args()
  code = _check_nginx()
  if code != 0:
    sys.exit(code)
  sys.exit(subprocess.call(["systemctl", "restart", "nginx"]))


def ln(args=None):
  if args is None:
    argp = argparse.ArgumentParser("ms2-ln", description="создание символьной ссылки с абсолютным путём к файлу")
    argp.add_argument("-f", "--force", action="store_true", help="принудительное создание ссылки")
    argp.add_argument("file", help="путь к файлу, на который будет указывать ссылка")
    argp.add_argument("link", help="путь к ссылке для создания")
    args = argp.parse_args()
  dest = _resolv_target_path(args.file, args.link)
  if args.force:
    ms.path.delete(dest)
  src = os.path.realpath(args.file)
  os.symlink(src, dest)


def which_real(args=None, **kw):
  if args is None:
    argp = argparse.ArgumentParser("ms2-which_real", description="поиск исполняемого файла")
    argp.add_argument("--force-link", action="store_true", help="принудительно создавать ссылки (если указаны)")
    argp.add_argument("--hardlink-to", help="создать жесткую ссылку в указанном месте")
    argp.add_argument("--symlink-to", help="создать символичную ссылку в указанном месте")
    argp.add_argument("-m", "--mode", type=int, help="требуемые права доступа")
    argp.add_argument("-n", "--no-newline", action="store_true", help="не писать новую строку")
    argp.add_argument("-p", "--path", help="пути поиска")
    argp.add_argument("cmd", help="название команды")
    args = argp.parse_args()
  if args.mode:
    kw["mode"] = args.mode
  if args.path:
    kw["path"] = args.path
  result = ms.utils.which_real(args.cmd, **kw)
  if result is None:
    sys.exit(1)
  if args.no_newline:
    print(result, end="")
  else:
    print(result)
  code = 0
  if args.hardlink_to:
    try:
      hdest = _resolv_target_path(result, args.hardlink_to)
      if args.force_link:
        ms.path.delete(hdest)
      os.link(result, hdest)
    except Exception as exc:
      code = 2
      log("Failed to create hard link: %r", exc)
  if args.symlink_to:
    try:
      sdest = _resolv_target_path(result, args.symlink_to)
      if args.force_link:
        ms.path.delete(sdest)
      os.symlink(result, sdest)
    except Exception as exc:
      code = 2
      log("Failed to create symbolic link: %r", exc)
  sys.exit(code)


def rand(args=None):
  if args is None:
    argp = argparse.ArgumentParser("ms2-random")
    argp.description = "Генератор случайных данных"
    argp.add_argument("-t", "--type", default="b64url", help="тип выходных данных. По умолчанию base64urlsafe")
    argp.add_argument("size", type=int, default=32, nargs="?", help="размер выходной строки")
    args = argp.parse_args()
  raw = os.urandom(args.size)
  t = str(args.type).lower()
  if t in ("base64", "b64"):
    sys.stdout.buffer.write(base64.b64encode(raw)[:args.size])
  elif t in ("base64urlsafe", "base64url", "b64urlsafe", "b64url"):
    sys.stdout.buffer.write(base64.urlsafe_b64encode(raw)[:args.size])
  elif t in ("bytes", "raw"):
    sys.stdout.buffer.write(raw)
  elif t == "hex":
    sys.stdout.write(raw.hex()[:args.size])
  else:
    print(f"Неизвестный тип: {t}", file=sys.stderr)
    print("Допустимые типы:", file=sys.stderr)
    print("  base64, b64", file=sys.stderr)
    print("  base64urlsafe, base64url, b64urlsafe, b64url", file=sys.stderr)
    print("  bytes, raw", file=sys.stderr)
    print("  hex", file=sys.stderr)
    sys.exit(1)
