import boto3
from io import BytesIO
from urllib.parse import unquote_plus
from PIL import Image

s3 = boto3.client("s3")

SOURCE_PREFIX = "uploads/"
DEST_PREFIX = "resized/"
RESIZE_SIZE = (300, 300)


def lambda_handler(event, context):

    for record in event["Records"]:

        bucket = record["s3"]["bucket"]["name"]
        key = unquote_plus(record["s3"]["object"]["key"])

        print(f"Bucket: {bucket}")
        print(f"Key: {key}")

        # Process only uploads/
        if not key.startswith(SOURCE_PREFIX):
            print("Not an uploads file")
            return

        filename = key.replace(SOURCE_PREFIX, "")
        output_key = DEST_PREFIX + filename

        try:
            print("Downloading image...")

            response = s3.get_object(
                Bucket=bucket,
                Key=key
            )

            image = Image.open(BytesIO(response["Body"].read()))
            print("Image opened")

            image.load()
            print("Image loaded")

            image.thumbnail(RESIZE_SIZE)
            print("Image resized")

            output = BytesIO()

            # Preserve format
            fmt = image.format if image.format else "JPEG"

            if fmt.upper() == "JPEG" and image.mode != "RGB":
                image = image.convert("RGB")

            image.save(output, format=fmt)
            output.seek(0)

            print("Uploading resized image...")

            s3.put_object(
                Bucket=bucket,
                Key=output_key,
                Body=output,
                ContentType=response["ContentType"]
            )

            print(f"Success: {output_key}")

        except Exception as e:
            print("ERROR:", str(e))
            raise e

    return {
        "statusCode": 200,
        "body": "Image resized successfully"
    }