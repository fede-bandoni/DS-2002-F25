#!/bin/bash

LOCAL_FILE=$1
BUCKET=$2
EXPIRES_IN=$3

if [ -z "$LOCAL_FILE" ] || [ -z "$BUCKET" ] || [ -z "$EXPIRES_IN" ]; then
    echo "Usage: $0 <local_file> <bucket_name> <expiration_seconds>"
    exit 1
fi

# Extract the actual filename (strip the path)
FILENAME=$(basename "$LOCAL_FILE")

echo "Uploading $LOCAL_FILE as $FILENAME to s3://$BUCKET/ ..."
aws s3 cp "$LOCAL_FILE" "s3://$BUCKET/$FILENAME"

if [ $? -ne 0 ]; then
    echo "Upload failed."
    exit 1
fi

echo "Upload successful."

echo "Generating presigned URL valid for $EXPIRES_IN seconds..."
URL=$(aws s3 presign --expires-in "$EXPIRES_IN" "s3://$BUCKET/$FILENAME")

if [ $? -ne 0 ]; then
    echo "Failed to generate presigned URL."
    exit 1
fi

echo "Presigned URL:"
echo "$URL"

