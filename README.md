#  How to compile the same $\LaTeX$ document on Overleaf, GitHub Actions, and locally with Docker
You don't want your latex files to live just on Overleaf. Make multiple copies of it, and make it compilable everywhere...

## Compile on Overleaf
Just import this project to Overleaf.

## Compile on GitHub Actions
The .github/workflows/compile_latex.yaml file will trigger an automatic compile on every push to GitHub. The compiled PDF can be downloaded as an artifact of the GitHub action.

## Compile locally with Docker
Use the [latex-docker](https://github.com/Yasu31/latex-docker) image

```bash
# Linux
docker run --rm -it -v $(pwd):/workdir yasu31/latex-docker bash -c "pdflatex root && bibtex root && pdflatex root && pdflatex root"
# Windows
docker run --rm -it -v ${pwd}:/workdir yasu31/latex-docker bash -c "pdflatex root && bibtex root && pdflatex root && pdflatex root" 
```

and one more thing...
# use latexdiff to compare two versions of a document

1. structure the latex source files as follows:
    ```
    your_project
    |- generate_diff.py (copy from this repo)
    |
    |- old/
    |   `- [source files for the old version]
    |- new/
    |   `- [source files for the new version]
    `- diff/
        `- [leave it empty]
    ```
2. go to this directory in the terminal and run `python3 generate_diff.py` in Docker
    ```bash
    # Linux
    docker run --rm -it -v $(pwd):/workdir yasu31/latex-docker bash -c "python3 generate_diff.py"
    # Windows
    docker run --rm -it -v ${pwd}:/workdir yasu31/latex-docker bash -c "python3 generate_diff.py"   
    ```
    tweak the command in the script to change how the changes appear
3. navigate to the diff/ directory and compile the generated latex document as you would a normal latex document