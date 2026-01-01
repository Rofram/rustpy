from robyn import Request, Robyn

import rustpy

app = Robyn(__file__)


@app.get("/:number")
def index(request: Request):
    number = int(request.path_params["number"])
    n = rustpy.fibonacci(number)
    return f"Hello World! The {number}th Fibonacci number is {n}."




if __name__ == "__main__":
    # create a configured "Session" class
    app.start(host="0.0.0.0", port=8080)
