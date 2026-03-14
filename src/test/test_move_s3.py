import faulthandler
from src.main.move.move_files import move_s3_to_s3
from src.main.utility.encrypt_decrypt import decrypt
from src.main.utility.s3_client_object import S3ClientProvider
from resources.dev import config
from src.main.utility.logging_config import *


faulthandler.enable()
aws_access_key = config.aws_access_key
aws_secret_key = config.aws_secret_key

s3_client_provider = S3ClientProvider(decrypt(aws_access_key),decrypt(aws_secret_key))
s3_client = s3_client_provider.get_client()
source_prefix= config.s3_source_directory
destination_prefix= config.s3_error_directory
file_name = "less_col_data.csv"

message =move_s3_to_s3(s3_client,config.bucket_name,source_prefix,destination_prefix,file_name)
logger.info(f"{message}")