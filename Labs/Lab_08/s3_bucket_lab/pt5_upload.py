import boto3
import requests
import os

url = "https://static1.squarespace.com/static/5ba956a916b6406fa63a6a71/t/611c3ff295fb8e2162263966/1629241330590/1-05.png?format=1500w"

local_filename = "studco.png"

response = requests.get(url)
with open(local_filename, "wb") as f:
    f.write(response.content)

s3 = boto3.client('s3', region_name='us-east-1')

bucket_name = "ds2002-f25-qrk9dd"
object_name = local_filename 

with open(local_filename, "rb") as data:
    s3.put_object(
        Bucket=bucket_name,
        Key=object_name,
        Body=data
    )


expires_in = 604800

presigned_url = s3.generate_presigned_url(
    'get_object',
    Params={'Bucket': bucket_name, 'Key': object_name},
    ExpiresIn=expires_in
)

print("Presigned URL:")
print(presigned_url)

