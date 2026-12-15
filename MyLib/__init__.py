__version__="0.1.0"

from .LoadData import kaggle as _kaggle

_DATASET="nguyentranggggg/raw-data-for-vietnam-meteorological-weather"
PATH=_kaggle.RAW_DIR

_kaggle.loading_dataset(_DATASET, PATH)
LIST_FILE=_kaggle.list_file()

__all__=["PATH", "LIST_FILE"]

if __name__=='__main__':
    pass