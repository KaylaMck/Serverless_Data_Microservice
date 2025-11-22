import json
import boto3
import csv
import io 

s3 = boto3.client('s3')

BUCKET_NAME = "de-october-individual-folders"
FILE_KEY = "McKenzie/students.csv"

def lambda_handler(event, context):
    try:
        response = s3.get_object(Bucket=BUCKET_NAME, Key=FILE_KEY)

        csv_content = (response['Body']
                        .read()
                        .decode('utf-8')
                        )

        csv_reader = csv.DictReader(io.StringIO(csv_content))

        data = list(csv_reader)

        final_response = {
            "metadata": {
                "total_rows": len(data)
            },
            "data": data
        }

        return {
            'statusCode': 200,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps(final_response)
        }

    except Exception as e:
        return {
            'statusCode': 500,
            'body': json.dumps({'error': str(e)})
        }