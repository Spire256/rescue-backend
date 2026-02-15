# ============================================================================
# FILE: services/file_upload.py
# ============================================================================
"""File upload services."""
import uuid
import os
from django.conf import settings


def upload_to_s3(file, folder='documents'):
    """
    Upload file to AWS S3.
    
    Returns: URL of uploaded file
    """
    if not settings.USE_S3:
        return upload_to_local(file, folder)
    
    try:
        import boto3
        from botocore.exceptions import NoCredentialsError
        
        s3_client = boto3.client(
            's3',
            aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
            aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY,
            region_name=settings.AWS_S3_REGION_NAME
        )
        
        # Generate unique filename
        ext = os.path.splitext(file.name)[1]
        filename = f"{folder}/{uuid.uuid4()}{ext}"
        
        # Upload file
        s3_client.upload_fileobj(
            file,
            settings.AWS_STORAGE_BUCKET_NAME,
            filename,
            ExtraArgs={'ACL': 'public-read'}
        )
        
        # Return URL
        url = f"https://{settings.AWS_S3_CUSTOM_DOMAIN}/{filename}"
        return url
        
    except NoCredentialsError:
        print("AWS credentials not available")
        return None
    except Exception as e:
        print(f"Upload failed: {str(e)}")
        return None


def upload_to_local(file, folder='documents'):
    """Upload file to local media directory."""
    
    # Create directory if it doesn't exist
    upload_path = os.path.join(settings.MEDIA_ROOT, folder)
    os.makedirs(upload_path, exist_ok=True)
    
    # Generate unique filename
    ext = os.path.splitext(file.name)[1]
    filename = f"{uuid.uuid4()}{ext}"
    file_path = os.path.join(upload_path, filename)
    
    # Save file
    with open(file_path, 'wb+') as destination:
        for chunk in file.chunks():
            destination.write(chunk)
    
    # Return URL
    url = f"{settings.MEDIA_URL}{folder}/{filename}"
    return url


def validate_file_size(file, max_size_mb=5):
    """Validate file size."""
    max_size_bytes = max_size_mb * 1024 * 1024
    
    if file.size > max_size_bytes:
        return False, f"File size exceeds {max_size_mb}MB limit"
    
    return True, "File size valid"


def validate_file_type(file, allowed_types=None):
    """Validate file type."""
    if allowed_types is None:
        allowed_types = ['image/jpeg', 'image/png', 'image/jpg', 'application/pdf']
    
    if file.content_type not in allowed_types:
        return False, f"File type not allowed. Allowed types: {', '.join(allowed_types)}"
    
    return True, "File type valid"
