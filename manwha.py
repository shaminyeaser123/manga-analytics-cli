from pathlib import Path
import pandas as pd
file=Path(__file__).parent
file_loc=file / "Dataset" / "manga_dataset.csv"
df=(pd.read_csv(file_loc))
def iterator(var):
    index=0
    for n in range(len(var)):
            print(var.iloc[index])
            print()
            index+=1
class Manga:
    def search_manga(self,manga_name):
        manga=df[df["title"].str.contains(manga_name,case=False)]
        sorted_manga=manga.sort_values(by=["score","rank"],ascending=False).head(20)
        iterator(sorted_manga)
    def top_10_highest_manga(self):
        top_10=(df.sort_values(by="score",ascending=False)).head(10)
        iterator(top_10)
    def top_10_lowest_manga(self):
        last_10=(df.sort_values(by="score",ascending=True)).head(10)
        iterator(last_10)
    def filter_by_genres(self,genres):
         new_df=df.dropna(subset=["genres"],axis=0)
         by_genres=new_df[new_df["genres"].str.contains(genres,case=False)]
         iterator(by_genres)
    def filter_by_score(self,score:float):
         filter_df=df.dropna(subset=["score"],axis=0)
         by_score=filter_df[filter_df["score"]>=score]
         top=by_score.sort_values(by="score")
         iterator(top)
    def score_genres(self,genres,score):
         filter_df=df.dropna(subset=["genres","score"],axis=0)
         filter_genres=filter_df[filter_df["genres"].str.contains(genres,case=False)]
         filter_score=filter_genres[filter_genres["score"]>=score]
         iterator(filter_score)
Manga().search_manga("Naruto")