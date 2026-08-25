import os
import subprocess

"""
a convenience script to easily generate latexdiffs for projects with multiple tex files

how to use:
1. copy the old version to old/, and the new version to new/
2. install latex, or use the docker image to enter latex-enabled environment
  `docker run --rm -it -v $(pwd):/workdir yasu31/latex-docker
3. run this script
4. go to the diff/ folder, and compile PDF:
```
pdflatex main
bibtex main
pdflatex main
pdflatex main
```
"""

# first copy everything in new/ to /diff (since materials like images can't be diff'ed)
subprocess.run(["cp", "-R", "new/.", "diff/"], check=True)

# find files that end in .tex in the old/ directory
tex_files = [f for f in os.listdir('old/') if f.endswith('.tex')]

for tex_file in tex_files:
    # run bash command to generate diff file
    print(f"diffing {tex_file}...")
    with open(os.path.join("diff", tex_file), "w", encoding="utf-8") as diff_file:
        subprocess.run(
            [
                "latexdiff",
                "-t",
                "BOLD",
                os.path.join("old", tex_file),
                os.path.join("new", tex_file),
            ],
            stdout=diff_file,
            check=True,
        )
    # BOLD, CFONT, FONTSTRIKE etc...
