# AWS Serverless Image Resizer

A serverless web application that automatically resizes uploaded images using AWS Lambda and Amazon S3.

## Overview

This project allows users to upload an image through a web interface. Once uploaded, AWS Lambda automatically resizes the image and stores the resized version inside another folder in the S3 bucket.

The frontend then displays both the original and resized images.

---

## Architecture

User
↓
Static Website (Amazon S3)
↓
Upload Image
↓
Amazon S3 (uploads/)
↓
S3 Event Trigger
↓
AWS Lambda (Python + Pillow)
↓
Resize Image
↓
Amazon S3 (resized/)
↓
Website Displays Resized Image

---

## AWS Services Used

- Amazon S3
- AWS Lambda
- IAM
- CloudWatch Logs

---

## Technologies

- Python
- JavaScript
- HTML
- CSS
- Pillow Library
- Boto3

---

## Features

- Upload JPG, PNG, and WEBP images
- Automatic image resizing
- Serverless architecture
- CloudWatch logging
- Progress indicator
- Image preview
- Download resized image
- Error handling

---

## Project Structure

```
lambda/
    lambda_function.py

website/
    index.html
    style.css
    script.js

screenshots/
```

---

## Lambda Workflow

1. Image uploaded to `uploads/`
2. S3 triggers Lambda
3. Lambda downloads image
4. Pillow resizes image
5. Image uploaded to `resized/`
6. Frontend displays resized image

---

## Folder Structure in S3

```
image-resized-zishu

uploads/
resized/
```

---

## IAM Permissions

- s3:GetObject
- s3:PutObject
- s3:ListBucket

---

## Screenshots

### Website

(Add screenshot)

### Upload

(Add screenshot)

### Resized Image

(Add screenshot)

### CloudWatch Logs

(Add screenshot)

---

## Future Improvements

- Multiple resize options
- Image compression
- Drag-and-drop upload
- AWS CloudFront
- API Gateway integration
- User authentication

---

## Author

**Qureshi Zishan**

#Note: all images and clues of this projects are present in screenshots folder