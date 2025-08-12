import json
import sys
import os

# Add the myapp directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..', 'myapp'))

from app import app

def handler(event, context):
    """
    AWS Lambda handler for Netlify Functions
    """
    # Extract HTTP method and path
    http_method = event.get('httpMethod', 'GET')
    path = event.get('path', '/')
    
    # Set up the request environment
    environ = {
        'REQUEST_METHOD': http_method,
        'PATH_INFO': path,
        'QUERY_STRING': event.get('queryStringParameters', ''),
        'CONTENT_TYPE': event.get('headers', {}).get('content-type', ''),
        'CONTENT_LENGTH': str(len(event.get('body', '') or '')),
        'HTTP_HOST': event.get('headers', {}).get('host', 'localhost'),
        'SERVER_NAME': 'localhost',
        'SERVER_PORT': '80',
        'wsgi.version': (1, 0),
        'wsgi.url_scheme': 'https',
        'wsgi.input': None,
        'wsgi.errors': sys.stderr,
        'wsgi.multithread': False,
        'wsgi.multiprocess': True,
        'wsgi.run_once': False,
    }
    
    if event.get('body'):
        environ['wsgi.input'] = event['body']
    
    # Handle the request
    with app.test_client() as client:
        if http_method == 'POST':
            response = client.post(path, data=event.get('body'), 
                                 content_type=environ['CONTENT_TYPE'])
        else:
            response = client.get(path)
        
        return {
            'statusCode': response.status_code,
            'headers': dict(response.headers),
            'body': response.get_data(as_text=True)
        }
