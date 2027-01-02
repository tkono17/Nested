import typer
import uvicorn
from nested.api import app as webapp
from nested.service import getDbService

NESTED_HOST = 'localhost'
NESTED_PORT = 7612

app = typer.Typer()

@app.command('run')
def run(host: str = NESTED_HOST, port: int = NESTED_PORT):
    """Run the FastAPI server."""
    print(f'Running FastAPI server at http://{host}:{port}')
    print(f'  app file is {webapp}')
    print(f'  db service: {getDbService()}')
    uvicorn.run(webapp, host=host, port=port)

def main():
    app()

if __name__ == "__main__":
    main()
