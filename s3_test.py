import boto3

s3 = boto3.client('s3')
bucket_name = 'coursera-course-bucket01'

# upload a file to the bucket
with open('test.txt', 'w') as f:
    f.write('This is a test file.')
    
s3.upload_file('test.txt', bucket_name, 'test.txt')


# list the files in the bucket
response = s3.list_objects_v2(Bucket=bucket_name)
for obj in response.get('Contents', []):
    print(obj['Key'])