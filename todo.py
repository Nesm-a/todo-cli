import argparse, json, os, sys

DB = os.path.expanduser(os.environ.get("TODO_DB", "~/.todo.json"))

def load():
    if not os.path.exists(DB):
        return []
    with open(DB) as f:
        return json.load(f)

def save(items):
    with open(DB, "w") as f:
        json.dump(items, f, indent=2)

def main(argv=None):
    p = argparse.ArgumentParser(prog="todo")
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add"); a.add_argument("text")
    sub.add_parser("list")
    d = sub.add_parser("done"); d.add_argument("index", type=int)
    r = sub.add_parser("rm"); r.add_argument("index", type=int)
    args = p.parse_args(argv)
    items = load()
    if args.cmd == "add":
        items.append({"text": args.text, "done": False})
    elif args.cmd == "list":
        for i, it in enumerate(items, 1):
            print(f"{i}. [{'x' if it['done'] else ' '}] {it['text']}")
        return 0
    elif args.cmd in ("done", "rm"):
        if not 1 <= args.index <= len(items):
            print("no such item", file=sys.stderr); return 1
        if args.cmd == "done":
            items[args.index-1]["done"] = True
        else:
            items.pop(args.index-1)
    save(items)
    return 0

if __name__ == "__main__":
    sys.exit(main())
