"""This file is the basic test o how to update and get the new value for the visitors
counter. This lacks the basic lambda structure and json response for the script"""

import boto3
#Initilise the client with the resource type
client = boto3.resource('dynamodb')

table=client.Table('CloudResumeVisitors')

#updates the table adding one visitor to the value and then returns the updated value
response = table.update_item(
    Key={'id':'views'},
    UpdateExpression='ADD visits :val1',
    ExpressionAttributeValues={
        ':val1': 1
    },
    ReturnValues='UPDATED_NEW'
)
newTotal=response['Attributes']['visits']


