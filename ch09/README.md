# Chapter 9. The Linux kernel as a case study

| File | What it contains |
|---|---|
| `Kconfig` | The task manager written in Kconfig |
| `count_kconfig.py` | Counts symbols, types and relationships of a Kconfig or of a whole tree |
| `kconfig_to_uvl.py` | Translates a simple Kconfig into UVL |
| `task-manager-kconfig.uvl` | Result of translating `Kconfig` with the script above |

## Setting up the environment

This chapter has no installation of its own. It uses the `.venv` environment created at the root of the companion material by following the `README.md` at the root, with `pip install -r requirements.txt`, which already installs flamapy 2.9.0 and Kconfiglib 14.1.0. Activate it and enter this folder with `cd ch09`. All the commands in this file are run from here.

## Translating the task manager to UVL

```bash
python count_kconfig.py Kconfig
python kconfig_to_uvl.py Kconfig Manager > task-manager-kconfig.uvl
python -c "from flamapy.interfaces.python.flamapy_feature_model import FLAMAFeatureModel as F; print(F('task-manager-kconfig.uvl').configurations_number())"
```

`kconfig_to_uvl.py` warns that it ignores `MAX_TASKS`, which is not Boolean. The last command prints 440. The original model of the task manager has 288 products. The difference is explained in the chapter.

## Configuring the task manager with Kconfiglib

The Kconfiglib commands read the `Kconfig` file in the current folder. From another folder they fail with `No such file or directory: 'Kconfig'`.

```bash
alldefconfig            # writes .config with the default values
setconfig INTERFACE_WEB=y
setconfig PERSISTENCE_MEMORY=y NOTIFICATIONS=y   # rejected
menuconfig              # text interface; on Windows, first: pip install windows-curses
```

## Downloading only the kernel's Kconfig files

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/torvalds/linux.git
cd linux
git sparse-checkout set --no-cone '**/Kconfig*' '**/Makefile'
cd ..
python count_kconfig.py linux
```

With version 7.4-rc7, downloaded on December 15, 2026, the clone takes up less than 40 MB (about 30 MB of files, 37 MB on disk) and the count gives 1,973 files, 22,987 entries and 22,171 distinct symbols. With another version you will get different figures.

The solutions to the exercises are in `../solutions/ch09.md`.
