import typer
from morse import encode_file, decode_file
from sound import UNIT

app = typer.Typer()

@app.command()
def encode(text: str, file_name: str, unit_length: float=UNIT):
    encode_file(text, file_name, unit_length)
    print(f"Done! Check {file_name}")

@app.command()
def decode(file_name: str, unit_length: float | None = None):
    text = decode_file(file_name, unit_length)
    print(f"Decoded value is: {text}")

if __name__ == "__main__":
    app()
