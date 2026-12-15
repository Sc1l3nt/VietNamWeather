__version__="0.1.0"

from pathlib import Path
import kagglehub

RAW_DIR= Path.cwd()/"Data"/"raw_data"

def loading_dataset(link:str, dir:Path = RAW_DIR)->None:
    dataset=link.replace('https://www.kaggle.com/datasets/','')
    path = kagglehub.dataset_download(dataset,output_dir=dir)
    return Path(path)

def list_file()->list[str]:
    return [file.name for file in RAW_DIR.iterdir() if file.is_file()]

__all__=["loading_dataset", "_RAW_DIR", "list_file"]

if __name__=='__main__':
    pass