from orchestrator.router import route_task

tests = [
    ("fix typo in README", 1),
    ("rename variable x to count", 1),
    ("add docstring to auth system", 1),
    ("add pagination to users API", 3),
    ("security audit of login", 2),
    ("refactor entire auth module", 5),
    ("update logger usage", 12),
    ("migrate production database", 8),
]

for task, files in tests:
    d = route_task(task, files)
    print(f"{d.model:<18} {task!r} ({files} files)")
    print(f"    {d.reason}")
