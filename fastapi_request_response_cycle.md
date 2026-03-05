# Complete FastAPI Request → Response Cycle

Since you're learning **FastAPI + Pydantic**, it's very useful to
understand the **full lifecycle of a request**.\
This document explains the **actual internal flow step-by-step** so you
build a strong backend mental model.

------------------------------------------------------------------------

# Complete FastAPI Request → Response Cycle

We will assume this API:

``` python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Patient(BaseModel):
    name: str
    age: int

@app.post("/patient")
def create_patient(patient: Patient):
    return patient
```

Now let's see **what actually happens internally**.

------------------------------------------------------------------------

# 1️⃣ Client Sends HTTP Request

The client (browser, Postman, frontend, mobile app) sends an HTTP
request.

Example request:

    POST /patient HTTP/1.1
    Content-Type: application/json

Request Body:

``` json
{
 "name": "Bravo",
 "age": 35
}
```

At this stage the data is just **raw JSON text**.

------------------------------------------------------------------------

# 2️⃣ Request Reaches the ASGI Server

FastAPI itself doesn't run the server.

An **ASGI server** handles the request.

Common ASGI server:

Uvicorn

Flow:

    Client
      ↓
    Internet
      ↓
    Uvicorn (ASGI server)
      ↓
    FastAPI application

The ASGI server converts the HTTP request into a **Python ASGI scope +
body stream**.

------------------------------------------------------------------------

# 3️⃣ FastAPI Receives the Request

FastAPI is built on Starlette.

Starlette handles:

• Routing\
• Request parsing\
• Middleware\
• Background tasks

Flow now:

    Uvicorn
       ↓
    Starlette Router
       ↓
    Matching endpoint

Starlette checks:

    POST /patient

and finds this function:

``` python
create_patient()
```

------------------------------------------------------------------------

# 4️⃣ FastAPI Reads the Request Body

FastAPI now:

1.  Reads raw body bytes
2.  Detects `Content-Type: application/json`
3.  Converts JSON → Python dictionary

Example:

``` python
{
 "name": "Bravo",
 "age": 35
}
```

So now we have:

    JSON text → Python dict

------------------------------------------------------------------------

# 5️⃣ FastAPI Detects Function Type Hints

FastAPI inspects the function:

``` python
def create_patient(patient: Patient)
```

It sees:

    patient: Patient

This means:

    Request body must match Patient model

FastAPI now prepares **Pydantic validation**.

------------------------------------------------------------------------

# 6️⃣ Pydantic Model Creation (Deserialization)

FastAPI passes the dictionary to Pydantic.

Example internally:

``` python
Patient(**request_dict)
```

Which means:

``` python
Patient(
   name="Bravo",
   age=35
)
```

This step is called:

    DESERIALIZATION
    JSON → Python Object

Handled by Pydantic.

------------------------------------------------------------------------

# 7️⃣ Data Validation Happens

Pydantic now checks:

  Field   Check
  ------- -----------------
  name    must be string
  age     must be integer

If invalid:

Example request:

``` json
{
 "name": "Bravo",
 "age": "thirty"
}
```

Pydantic throws validation error.

FastAPI automatically returns:

    HTTP 422 Unprocessable Entity

Example response:

``` json
{
 "detail": [
  {
   "loc": ["body","age"],
   "msg": "value is not a valid integer"
  }
 ]
}
```

Your function **never runs** if validation fails.

------------------------------------------------------------------------

# 8️⃣ Function Execution

If validation succeeds:

FastAPI calls your function:

``` python
create_patient(patient=Patient(name="Bravo", age=35))
```

Now inside your function:

    patient → Python object

Type:

    <class 'Patient'>

So you are working with **real Python objects**, not JSON.

------------------------------------------------------------------------

# 9️⃣ Your Business Logic Runs

Example:

``` python
def create_patient(patient: Patient):
    patient.age += 1
    return patient
```

You can:

• save to database\
• call other services\
• modify data\
• perform calculations

------------------------------------------------------------------------

# 🔟 FastAPI Prepares the Response

Your function returns:

    Patient(name="Bravo", age=36)

But HTTP responses must be **JSON**.

So FastAPI must convert the object.

------------------------------------------------------------------------

# 1️⃣1️⃣ Serialization Happens

FastAPI now serializes the object.

Internally equivalent to:

``` python
patient.model_dump()
```

Result:

``` python
{
 "name": "Bravo",
 "age": 36
}
```

This step is:

    SERIALIZATION
    Python Object → JSON compatible dict

------------------------------------------------------------------------

# 1️⃣2️⃣ JSON Encoding

FastAPI converts the dictionary to JSON text.

    dict → JSON string

Example response body:

``` json
{
 "name": "Bravo",
 "age": 36
}
```

------------------------------------------------------------------------

# 1️⃣3️⃣ HTTP Response Sent Back

The response travels back:

    FastAPI
       ↓
    Starlette
       ↓
    Uvicorn
       ↓
    Internet
       ↓
    Client

Response:

    HTTP/1.1 200 OK
    Content-Type: application/json

Body:

``` json
{
 "name": "Bravo",
 "age": 36
}
```

------------------------------------------------------------------------

#  Complete Mental Model

    CLIENT
      ↓
    HTTP Request
      ↓
    Uvicorn (ASGI Server)
      ↓
    Starlette Router
      ↓
    FastAPI Endpoint
      ↓
    JSON Body
      ↓
    Python dict
      ↓
    Pydantic Validation
      ↓
    Pydantic Model Object
      ↓
    Your Python Logic
      ↓
    Return Object
      ↓
    Pydantic Serialization
      ↓
    dict
      ↓
    JSON Encoding
      ↓
    HTTP Response
      ↓
    CLIENT

------------------------------------------------------------------------

# Ultra Short Version

    JSON Request
         ↓
    FastAPI reads body
         ↓
    Pydantic validates
         ↓
    Python object created
         ↓
    Your function runs
         ↓
    Return object
         ↓
    FastAPI serializes
         ↓
    JSON Response

------------------------------------------------------------------------

**Key Idea:**

    JSON → Python → JSON
