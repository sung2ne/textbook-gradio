from huggingface_hub import HfApi

api = HfApi()

# 단일 파일 업로드
api.upload_file(
    path_or_fileobj="app.py",
    path_in_repo="app.py",
    repo_id="username/my-space",
    repo_type="space",
)

# 폴더 전체 업로드
api.upload_folder(
    folder_path="./my_app",
    repo_id="username/my-space",
    repo_type="space",
)
