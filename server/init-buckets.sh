#!/bin/sh
# Run by the storage-init service: create Torus's buckets in RustFS and make
# the media bucket publicly readable. Every step tolerates "already done".
set -eu

S3="aws --endpoint-url http://storage:9000 --region ${AWS_REGION:-us-east-1}"

i=0
until $S3 s3api list-buckets >/dev/null 2>&1; do
    i=$((i + 1))
    if [ "$i" -ge 60 ]; then
        echo "storage did not answer within 60 s" >&2
        exit 1
    fi
    sleep 1
done

for bucket in "$S3_MEDIA_BUCKET_NAME" "$S3_XAPI_BUCKET_NAME" "$BLOB_STORAGE_BUCKET_NAME"; do
    if $S3 s3api head-bucket --bucket "$bucket" >/dev/null 2>&1; then
        echo "bucket $bucket exists"
    else
        $S3 s3api create-bucket --bucket "$bucket" >/dev/null
        echo "bucket $bucket created"
    fi
done

# Anonymous GetObject on media only. The xAPI and blob buckets stay private.
$S3 s3api put-bucket-policy --bucket "$S3_MEDIA_BUCKET_NAME" --policy "{
  \"Version\": \"2012-10-17\",
  \"Statement\": [{
    \"Sid\": \"PublicRead\",
    \"Effect\": \"Allow\",
    \"Principal\": \"*\",
    \"Action\": \"s3:GetObject\",
    \"Resource\": \"arn:aws:s3:::$S3_MEDIA_BUCKET_NAME/*\"
  }]
}"
echo "bucket $S3_MEDIA_BUCKET_NAME is public-read"
