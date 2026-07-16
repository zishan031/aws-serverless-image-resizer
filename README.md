<img width="1366" height="768" alt="Screenshot (182)" src="https://github.com/user-attachments/assets/76d4b0bf-97ea-48f8-b962-a746066ddc54" />
<img width="1366" height="768" alt="Screenshot (183)" src="https://github.com/user-attachments/assets/0933bd2d-388d-422c-8344-7c813f039f7d" />
<img width="1366" height="768" alt="Screenshot (184)" src="https://github.com/user-attachments/assets/fa1ba591-d372-440c-8b23-f6ddbc323d97" />
<img width="1366" height="768" alt="Screenshot (185)" src="https://github.com/user-attachments/assets/a4bad6fe-06fe-4562-9228-a5d6871c0c3a" />


# AWS Serverless Image Resizer

A serverless web application that automatically resizes images uploaded by users using **AWS Lambda**, **Amazon S3**, and **Python (Pillow)**.

---

## Project Overview

This project demonstrates an event-driven serverless architecture on AWS.

When a user uploads an image through the web application:

1. The image is uploaded to the `uploads/` folder in an Amazon S3 bucket.
2. An S3 ObjectCreated event triggers an AWS Lambda function.
3. The Lambda function downloads the image.
4. The image is resized using the Pillow library.
5. The resized image is stored in the `resized/` folder.
6. The website automatically displays the resized image and allows it to be downloaded.

---

## Architecture

```
User
   │
   ▼
Static Website (Amazon S3)
   │
   ▼
Upload Image
   │
   ▼
Amazon S3 (uploads/)
   │
   ▼
S3 Event Notification
   │
   ▼
AWS Lambda (Python + Pillow)
   │
   ▼
Resize Image
   │
   ▼
Amazon S3 (resized/)
   │
   ▼
Display & Download Resized Image
```

---

## AWS Services Used

- Amazon S3
- AWS Lambda
- IAM
- Amazon CloudWatch

---

## Technologies Used

- Python
- Pillow
- Boto3
- HTML
- CSS
- JavaScript

---

## Features

- Upload JPG, JPEG, PNG, and WEBP images
- Automatic image resizing
- Event-driven architecture
- CloudWatch logging
- Upload progress indicator
- Original and resized image preview
- Download resized image
- Error handling

---

## Folder Structure

```
aws-serverless-image-resizer/
│
├── lambda/
│   └── lambda_function.py
│
├── website/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── screenshots/
│
├── README.md
└── .gitignore
```

---

## S3 Bucket Structure

```
image-resized-zishu/

uploads/
resized/
```

---

## Lambda Workflow

- Triggered by S3 ObjectCreated events
- Downloads uploaded image
- Resizes image using Pillow
- Uploads resized image to the `resized/` folder
- Logs execution details to CloudWatch

---

## IAM Permissions Required

- s3:GetObject
- s3:PutObject
- s3:ListBucket

---

## Screenshots

### Home Page

_Add screenshot here_

### Uploading Image

_Add screenshot here_

### Resized Image

_Add screenshot here_

### Amazon S3 Bucket

_Add screenshot here_

### AWS Lambda

_Add screenshot here_

### CloudWatch Logs

_Add screenshot here_

---

## Future Improvements

- Multiple resize options
- Image compression levels
- Drag-and-drop upload enhancements
- CloudFront CDN integration
- API Gateway
- User authentication

---

## Author

**Qureshi Zishan**

- GitHub: https://github.com/YOUR_GITHUB_USERNAME
- LinkedIn: https://linkedin.com/in/YOUR_LINKEDIN_PROFILE

---

## License

This project is licensed under the MIT License.

##The project clue and images are present in screenshot folder
