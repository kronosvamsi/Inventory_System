""" Base DB exception """

from functools import wraps
from exceptions import ProductNotFoundError
import logging
import inspect
from sqlalchemy.exc import IntegrityError, OperationalError,SQLAlchemyError

def db_exc_handler(func):
    
    def get_db_session(*args, **kwargs):
        if "db" in kwargs:
            return kwargs['db']
        for arg in args:
            if hasattr(arg, "rollback") and callable(getattr(arg, "rollback")):
                return arg
        return None
    
    def handle_sync_rollback(db_session, error):
        if db_session:
            try:
                logging.warning(f"Rollback Database transaction due to error: {str(error)} ")
                db_session.rollback()
            except Exception as rollback_err:
                logging.critical(f"Failed to rollback database: {str(rollback_err)}")
    
    async def handle_rollback(db_session, error):
        if db_session:
            try:
                logging.warning(f"Rollback Database transaction due to error: {str(error)} ")
                await db_session.rollback()
            except Exception as rollback_err:
                logging.critical(f"Failed to rollback database: {str(rollback_err)}")
    
    if inspect.iscoroutinefunction(func):
        @wraps(func)
        async def async_wrapper(*args, **kwargs):
            try:
                
                return await func(*args, **kwargs)

            except SQLAlchemyError as err:
                db_session = get_db_session(*args, **kwargs)
                await handle_rollback(db_session,err)
                raise 
        
        return async_wrapper
    else:
        @wraps(func)
        def sync_wrapper(*args, **kwargs):
            try:
                return func(*args, **kwargs)
            except SQLAlchemyError as err:
                db_session = get_db_session(*args, **kwargs)
                handle_sync_rollback(db_session,err)
                raise 
        return sync_wrapper
