from pathlib import Path
import kagglehub

__DEFAULT_LINK='https://www.kaggle.com/datasets/'
__RAW_DIR= Path.cwd()/"Data"/"raw_data"

def loading_dataset(link:str, dir:Path = __RAW_DIR)->None:
    dataset=link.replace(__DEFAULT_LINK,'')
    path = kagglehub.dataset_download(dataset,output_dir=dir)
    return Path(path)

def list_file()->list[str]:
    return [file.name for file in __RAW_DIR.iterdir() if file.is_file()]

if __name__=='__main__':
    pass