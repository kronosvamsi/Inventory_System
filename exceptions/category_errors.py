from fastapi import Request
from fastapi.responses import JSONResponse
from fastapi import status


class CategoryDuplicateError(Exception):
    def __init__(self, message:str, id:int):
        self.message = message
        self.id = id
        super().__init__(message)


class CategoryNotFoundError(Exception):
     def __init__(self, message:str, id:int):
        self.message = message
        self.id = id
        super().__init__(message)


async def category_duplicate_handler(request:Request, exc:CategoryDuplicateError):
    return JSONResponse(
        status_code =  status.HTTP_409_CONFLICT,
        content = { "error":"CATEGORY DUPLICATION", "msg":exc.message, "id":exc.id}
    )

async def category_not_found_handler(request:Request, exc:CategoryNotFoundError):
    return JSONResponse(
        status_code= status.HTTP_404_NOT_FOUND,
        content = { "error":"CATEGORY NOT FOUND", "msg":exc.message, "id":exc.id}
    )


category_handlers={
    CategoryDuplicateError : category_duplicate_handler,
    CategoryNotFoundError : category_not_found_handler
}