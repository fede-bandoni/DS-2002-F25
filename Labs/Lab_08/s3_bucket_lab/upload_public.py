import boto3

s3 = boto3.client('s3', region_name='us-east-1')
bucket = 'ds2002-f25-qrk9dd'
local_file = '/Users/fede_bandoni/Downloads/IMG_2407.JPG'

key = 'IMG_2407.JPG'

# 1. Open the file in binary read mode ('rb')
with open(local_file, 'rb') as data:
    resp = s3.put_object(
        Body=data,        # PASS THE OPEN FILE OBJECT HERE
        Bucket=bucket,
        Key=key,    # This is the destination key/path in S3
	ACL='public-read'
)

