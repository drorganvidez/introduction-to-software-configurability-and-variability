"""Translates a simple Kconfig into a UVL model.

Usage
    python kconfig_to_uvl.py Kconfig Root > model.uvl

Translation rules
- each choice is a mandatory feature with an alternative
  group, placed under the root or under the symbol it depends on
- each bool or tristate config is an optional feature, placed
  under the symbol it depends on if there is only one
- any other dependency and every select become constraints
- int, string and hex options are ignored and reported

It does not understand source, if, menu or macros. It works for
small files like the task manager's, not for the whole kernel.
"""
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")


class Node:
    def __init__(self, name, type):
        self.name, self.type = name, type
        self.depends, self.selects = None, []
        self.choice = None        # choice that contains it
        self.children = []


def identifier(text):
    return re.sub(r"\W+", "_", text.strip()).strip("_")


def read(path):
    nodes, current, choice = {}, None, None
    counter = 0
    for line in open(path, encoding="utf-8"):
        s = line.strip()
        if s.startswith("choice"):
            counter += 1
            choice = Node(f"Choice{counter}", "choice")
            nodes[choice.name] = current = choice
        elif s == "endchoice":
            choice = current = None
        elif m := re.match(r"(?:menu)?config\s+(\w+)", s):
            current = Node(m.group(1), None)
            current.choice = choice
            nodes[current.name] = current
        elif current is None:
            continue
        elif m := re.match(r"prompt\s+\"(.*)\"", s):
            if current.type == "choice":
                del nodes[current.name]
                current.name = identifier(m.group(1))
                nodes[current.name] = current
        elif m := re.match(r"(bool|tristate|int|string|hex)\b", s):
            current.type = m.group(1)
        elif m := re.match(r"depends\s+on\s+(.+)", s):
            current.depends = m.group(1).strip()
        elif m := re.match(r"select\s+(\w+)", s):
            current.selects.append(m.group(1))
    return nodes


def expression(text):
    return text.replace("&&", "&").replace("||", "|")


def translate(nodes, root):
    constraints, ignored = [], []
    tree = Node(root, "root")
    for n in nodes.values():
        if n.type in ("int", "string", "hex"):
            ignored.append(n.name)
            continue
        if n.choice is not None:
            n.choice.children.append(n)
            if n.depends:
                constraints.append(f"{n.name} => "
                                   f"{expression(n.depends)}")
        elif n.depends in nodes:
            nodes[n.depends].children.append(n)
        else:
            tree.children.append(n)
            if n.depends:
                constraints.append(f"{n.name} => "
                                   f"{expression(n.depends)}")
        for s in n.selects:
            constraints.append(f"{n.name} => {s}")
    return tree, constraints, ignored


def write(n, level, output):
    indent = "    " * level
    output.append(f"{indent}{n.name}")
    if n.type == "choice":
        output.append(f"{indent}    alternative")
        for c in n.children:
            write(c, level + 2, output)
        return
    mandatory = [c for c in n.children if c.type == "choice"]
    optional = [c for c in n.children if c.type != "choice"]
    for group, children in (("mandatory", mandatory),
                            ("optional", optional)):
        if children:
            output.append(f"{indent}    {group}")
            for c in children:
                write(c, level + 2, output)


def main():
    nodes = read(sys.argv[1])
    root = sys.argv[2] if len(sys.argv) > 2 else "Root"
    tree, constraints, ignored = translate(nodes, root)
    output = ["features"]
    write(tree, 1, output)
    if constraints:
        output.append("")
        output.append("constraints")
        output += [f"    {c}" for c in constraints]
    print("\n".join(output))
    for name in ignored:
        print(f"warning: {name} is not Boolean and is ignored",
              file=sys.stderr)


if __name__ == "__main__":
    main()
