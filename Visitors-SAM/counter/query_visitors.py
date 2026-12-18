import boto3
import json

client = boto3.resource('dynamodb')
table = client.Table('CloudResumeVisitors')

def lambda_handler(event, context):
    
    query = table.get_item(
        Key={'id':'views'},
    )
    item = int(query['Item']['visits'])
    data={'visits':item}
    body=json.dumps(data)
    response={
        "statusCode":200,
        "headers":{
            'Content-Type':'application/json',
            'Access-Control-Allow-Origin':'https://berruecodd.dev'
        },
        "body":body
    }
    return response
