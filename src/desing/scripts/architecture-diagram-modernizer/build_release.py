from pathlib import Path

from zipfile import ZipFile


ROOT = Path(
    "../"
).resolve()

OUTPUT = (

    ROOT /

    "architecture-diagram-modernizer.zip"

)


def build():

    with ZipFile(
            OUTPUT,
            "w") as archive:

        for file in ROOT.rglob("*"):

            if file.is_file():

                archive.write(
                    file,
                    arcname=file.relative_to(
                        ROOT
                    )
                )

    print(
        f"Created: {OUTPUT}"
    )


if __name__ == "__main__":

    build()