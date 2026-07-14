from fastapi import FastAPI, Request
from contextlib import asynccontextmanager
from src.database import init_db
from starlette.exceptions import HTTPException as StarletteHTTPException
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from src.api import register_routes
from fastapi.middleware.cors import CORSMiddleware

@asynccontextmanager
async def lifespan(app: FastAPI):
	# Initialize the database when the application starts
	await init_db()
	yield
	# You can add any cleanup code here if needed when the application shuts down

app = FastAPI(lifespan=lifespan)

# Add CORS middleware for React frontend
app.add_middleware(
	CORSMiddleware,
	allow_origins=["*"],
	allow_credentials=True,
	allow_methods=["*"],
	allow_headers=["*"],
)

# Standardize HTTPException
@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(request: Request, exc: StarletteHTTPException):
	return JSONResponse(
		status_code=exc.status_code,
		content={
			"status": "error",
			"message": exc.detail,
			"code": exc.status_code
		}
	)

# Standardize Validation Errors
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
	errors = exc.errors()
	# Extract a friendly message from the first error
	first_error = errors[0]
	field = ".".join(map(str, first_error["loc"]))
	msg = first_error["msg"]
	# Provide a universal error structure
	message = f"Validation Error: {field} - {msg}"
	
	return JSONResponse(
		status_code=422,
		content={
			"status": "error",
			"message": message,
			"details": errors,
			"code": 422
		}
	)

register_routes(app)