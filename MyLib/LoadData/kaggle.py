import os
from pathlib import Path
import kagglehub

# Thư mục chứa file .py đang chạy
__DEFAULT_LINK='https://www.kaggle.com/datasets/'
__DATASET="nguyentranggggg/raw-data-for-vietnam-meteorological-weather"
__RAW_DIR= Path.cwd()/"Data"/"raw_data"

def loading_dataset(link:str)->Path:
    dataset=link.replace(__DEFAULT_LINK,'')
    path = kagglehub.dataset_download(dataset,output_dir=__RAW_DIR)
    print("Thư mục dữ liệu:", path)
    return Path(path)

def list_file()->[]:
    return [file.name for file in __RAW_DIR.iterdir() if file.is_file()]

if __name__=='__main__':
    print(list_file())