import MyLib

link="https://www.kaggle.com/datasets/nguyentranggggg/raw-data-for-vietnam-meteorological-weather"
path=MyLib.loading_dataset(link)
file_names=MyLib.list_file()
print(file_names)