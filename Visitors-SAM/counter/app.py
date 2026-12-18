import boto3
import json

client = boto3.resource('dynamodb')
table=client.Table('CloudResumeVisitors')

def lambda_handler(event, context):
    #updates the table adding one visitor to the value and then returns the updated value
    query = table.update_item(
        Key={'id':'views'},
        UpdateExpression='ADD visits :val1',
        ExpressionAttributeValues={
            ':val1': 1
        },
        ReturnValues='UPDATED_NEW'
    )
    newTotal=int(query['Attributes']['visits'])

    data={'visits':newTotal}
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


