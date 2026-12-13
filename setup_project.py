from pathlib import Path

folders = [

    "scripts",

    "tests",

    ".github/workflows",

]

for folder in folders:

    Path(
        folder
    ).mkdir(

        parents=True,
        exist_ok=True

    )

print(
    "Project initialized"
)