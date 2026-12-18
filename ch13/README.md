# Chapter 13. A complete product line with SPLENT

SPLENT needs Git, GNU Make and Docker with at least 4 CPUs, 8 GB of memory and about 20 GB of free disk space, and it works on Linux, macOS or WSL. The installation is described in the chapter and at https://docs.splent.io. Everything in this folder was checked in December 2026 with CLI 1.71.2 and framework 1.38.0. If you have another version and something does not match, the documentation prevails.

## Files

| File | What it is for |
|---|---|
| `splent_feature_notes/` | Code of the notes feature from Sections 13.8 and 13.9 |
| `splent_feature_notes_tags/` | Code of the tags refinement feature from Section 13.10 |
| `task-manager-splent.uvl` | Starting model for the final lab |

`splent feature:create splent-io/splent_feature_notes` generates the feature in `splent_feature_notes/`, with the code in `splent_feature_notes/src/splent_io/splent_feature_notes/`. Copy the files from `splent_feature_notes/` in this folder over it, keeping the subfolders of `templates`. `__init__.py` and `repositories.py` are the ones the command generates and you do not need to change them. They are here so that you can see the whole. The same applies to the refinement feature after `splent feature:refine splent_feature_notes_tags`.

These files are modules that Flask loads inside the container, not scripts to run with `python`.

`task-manager-splent.uvl` is a starting model for the product line, with the `org` and `package` attributes that SPLENT uses to find each package. Replace `your-org` with your organization. `auth` and `session_filesystem` are features already published by `splent-io`. The second one is there because a SPLENT application needs some feature that stores the sessions, and without it the derivation fails.

## Without Docker

You can analyze the model of the lab with flamapy from the `ch13` folder, with the environment from the README at the root activated.

```bash
python -c "from flamapy.interfaces.python.flamapy_feature_model import FLAMAFeatureModel as F; fm = F('task-manager-splent.uvl'); print(fm.configurations_number(), fm.core_features())"
```

```
8 ['taskman_spl', 'auth', 'session_filesystem', 'tasks']
```

These are the same 8 configurations that `splent spl:configurations taskman_spl` counts.

## Lab. The task manager as a product line

The assignment, divided into steps with a check for each one, is in the chapter. The solution, with the code of each feature and the commands, is in `../solutions/ch13.md`.
