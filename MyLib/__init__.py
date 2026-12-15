__version__="0.1.0"

from LoadData.kaggle import loading_dataset, list_file, __RAW_DIR
from pathlib import Path
import pandas as pd

__DATASET="nguyentranggggg/raw-data-for-vietnam-meteorological-weather"
PATH=__RAW_DIR
__STATION=pd.DataFrame({
    'station_id':['HN','DN','HCM']
})

loading_dataset(__DATASET, PATH)

def get_raw_data()->None:
    for file in list_file():
        df=pd.read_csv(PATH/file)
        print(df.head())

LIST_FILE=list_file()
__all__=["PATH", "LIST_FILE"]

if __name__=='__main__':
    get_raw_data()