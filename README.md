#  How to compile the same \LaTeX document on Overleaf, GitHub Actions, and locally with Docker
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