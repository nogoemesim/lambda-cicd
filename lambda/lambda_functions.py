import json

def lambda_handler (event,context):
    return{
        'statusCode': 200,
        'body': json.dumps ( 'hello from our CICD Github actions workflow vscode')
        
    }