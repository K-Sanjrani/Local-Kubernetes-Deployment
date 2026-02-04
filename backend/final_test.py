import sys
import os
sys.path.insert(0, os.getcwd())

print('Step 1: Importing modules...')
from fastapi import FastAPI
print('FastAPI imported')

from src.api.chat_endpoint import router as chat_router
print('Chat router imported')

from src.middleware.error_handler import setup_error_handlers
print('Error handlers imported')

print('Step 2: Creating app...')
app = FastAPI(title='Todo Management API', version='1.0.0')
print('App created')

print('Step 3: Setting up error handlers...')
setup_error_handlers(app)
print('Error handlers set up')

print('Step 4: Including router...')
app.include_router(chat_router)
print('Router included')

print('Step 5: Adding endpoints...')
@app.get('/')
async def root():
    return {'message': 'Welcome to the Todo Management API - FINAL'}

@app.get('/health')
async def health_check():
    return {'status': 'healthy', 'app': 'Todo Management API'}

print('Endpoints added')
print('Available routes:')
for route in app.routes:
    if hasattr(route, 'methods') and hasattr(route, 'path'):
        print(f'  {route.methods} {route.path}')

if __name__ == '__main__':
    print('Step 6: Starting server...')
    import uvicorn
    uvicorn.run(app, host='127.0.0.1', port=8008, log_level='info')
else:
    print('Script completed successfully')