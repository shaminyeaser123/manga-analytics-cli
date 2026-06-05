import manwha
try:
    while True:
        print('''
1.Search Manga
2.Top 10 Highest Rating Manga
3.Top 10 Lowest Rating Manga
4.Search by Genres
5.Filter by Score
6.Filter by Genres & Score
7.Exit''')
        inp=input("Enter Your Choice :")
        obj=manwha.Manga()
        if inp=="1":
            anime_name=input("Enter Anime Name :").strip()
            obj.search_manga(anime_name)
        elif inp=="2":
            obj.top_10_highest_manga()
        elif inp=="3":
            obj.top_10_lowest_manga()
        elif inp=="4":
            genres=input("Enter Genres :")
            obj.filter_by_genres(genres)
        elif inp=="5":
            score=float(input("Enter Score :"))
            obj.filter_by_score(score)
        elif inp=="6":
            genres=input("Enter Genres :")
            score=float(input("Enter Score :"))
            obj.score_genres(genres,score)
        elif inp=="7":
            break
        else:
            print("Invalid Choice ")
except ValueError as e:
    print(e)