import marimo

__generated_with = "0.23.9"
app = marimo.App()


@app.cell
def _():
    from pathlib import Path

    return (Path,)


@app.cell
def _(Path):
    text = Path("../LLMs-from-scratch/ch02/01_main-chapter-code/the-verdict.txt").read_text()
    print(text[:500])
    return (text,)


@app.cell
def _(text):
    len(text)
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
