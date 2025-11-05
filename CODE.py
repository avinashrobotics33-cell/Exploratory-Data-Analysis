Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
import pandas as pd
movies=pd.read_csv(r"C:\Users\Lenovo\Desktop\Pyhton_Practice\23-02-2022\Movie-Rating.csv")
movies
                                 Film  ... Year of release
0                (500) Days of Summer  ...            2009
1                         10,000 B.C.  ...            2008
2                          12 Rounds   ...            2009
3                          127 Rounds  ...            2010
4                           127 Hours  ...            2009
5                            17 Again  ...            2009
6                                2012  ...            2009
7                          27 Dresses  ...            2008
8                    30 Days of Night  ...            2007
9                 30 Minutres or Less  ...            2011
10                              50/50  ...            2011
11                         88 Minutes  ...            2007
12                 A Dangerous Method  ...            2011
13          A Nightmare on Elm Street  ...            2010
14                      A serious Man  ...            2009
15  A Very Harold and Kumar Christmas  ...            2011
16                          Abduction  ...            2011
17                Across the Universe  ...            2007
18                      Adventureland  ...            2009
19                       Albert Nobbs  ...            2011

[20 rows x 6 columns]
len(movies)
20
movies.shape
(20, 6)
movies.head()
                   Film      Genre  ...  Budget (million $)  Year of release
0  (500) Days of Summer     Comedy  ...                   8             2009
1           10,000 B.C.  Adventure  ...                 105             2008
2            12 Rounds      Action  ...                  20             2009
3            127 Rounds  Adventure  ...                  18             2010
4             127 Hours     Comedy  ...                  20             2009

[5 rows x 6 columns]
movies.tail()
                                 Film  ... Year of release
15  A Very Harold and Kumar Christmas  ...            2011
16                          Abduction  ...            2011
17                Across the Universe  ...            2007
18                      Adventureland  ...            2009
19                       Albert Nobbs  ...            2011

[5 rows x 6 columns]
movies.info()
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 20 entries, 0 to 19
Data columns (total 6 columns):
 #   Column                      Non-Null Count  Dtype 
---  ------                      --------------  ----- 
 0   Film                        20 non-null     object
 1   Genre                       20 non-null     object
 2   Rotten Tomatoes Ratings %   20 non-null     int64 
 3   Audience Rating %           20 non-null     int64 
 4   Budget (million $)          20 non-null     int64 
 5   Year of release             20 non-null     int64 
dtypes: int64(4), object(2)
memory usage: 1.1+ KB
movies.columns
Index(['Film', 'Genre', 'Rotten Tomatoes Ratings % ', 'Audience Rating %',
       'Budget (million $)', 'Year of release'],
      dtype='object')
movies.describe()
       Rotten Tomatoes Ratings %   ...  Year of release
count                   20.000000  ...         20.00000
mean                    52.450000  ...       2009.30000
std                     30.112902  ...          1.41793
min                      4.000000  ...       2007.00000
25%                     36.750000  ...       2008.75000
50%                     52.500000  ...       2009.00000
75%                     81.000000  ...       2011.00000
max                     93.000000  ...       2011.00000

[8 rows x 4 columns]
movies.columns=['Film','Genre','CriticRating','AudienceRating','BudgetMillions','Year']
movies
                                 Film      Genre  ...  BudgetMillions  Year
0                (500) Days of Summer     Comedy  ...               8  2009
1                         10,000 B.C.  Adventure  ...             105  2008
2                          12 Rounds      Action  ...              20  2009
3                          127 Rounds  Adventure  ...              18  2010
4                           127 Hours     Comedy  ...              20  2009
5                            17 Again     Action  ...             200  2009
6                                2012     Comedy  ...              30  2009
7                          27 Dresses     Horror  ...              32  2008
8                    30 Days of Night     Comedy  ...              28  2007
9                 30 Minutres or Less     Comedy  ...               8  2011
10                              50/50      Drama  ...              30  2011
11                         88 Minutes      Drama  ...              20  2007
12                 A Dangerous Method     Horror  ...              35  2011
13          A Nightmare on Elm Street      Drama  ...               7  2010
14                      A serious Man     Comedy  ...              19  2009
15  A Very Harold and Kumar Christmas     Action  ...              35  2011
16                          Abduction    Romance  ...              45  2011
17                Across the Universe    Comedy   ...              10  2007
18                      Adventureland      Drama  ...               8  2009
19                       Albert Nobbs   Adveture  ...             200  2011

[20 rows x 6 columns]
movies['Film']
0                  (500) Days of Summer
1                           10,000 B.C.
2                            12 Rounds 
3                            127 Rounds
4                             127 Hours
5                              17 Again
6                                  2012
7                            27 Dresses
8                      30 Days of Night
9                   30 Minutres or Less
10                                50/50
11                           88 Minutes
12                   A Dangerous Method
13            A Nightmare on Elm Street
14                        A serious Man
15    A Very Harold and Kumar Christmas
16                            Abduction
17                  Across the Universe
18                        Adventureland
19                         Albert Nobbs
Name: Film, dtype: object

movies.Film=movies.Film.astype('category')
movies.Film
0                  (500) Days of Summer
1                           10,000 B.C.
2                            12 Rounds 
3                            127 Rounds
4                             127 Hours
5                              17 Again
6                                  2012
7                            27 Dresses
8                      30 Days of Night
9                   30 Minutres or Less
10                                50/50
11                           88 Minutes
12                   A Dangerous Method
13            A Nightmare on Elm Street
14                        A serious Man
15    A Very Harold and Kumar Christmas
16                            Abduction
17                  Across the Universe
18                        Adventureland
19                         Albert Nobbs
Name: Film, dtype: category
Categories (20, object): ['(500) Days of Summer', '10,000 B.C.', '12 Rounds ', '127 Hours', ..., 'Abduction',
                          'Across the Universe', 'Adventureland', 'Albert Nobbs']
movies.Genre=movies.Genre.astype('category')
movies.Genre
0        Comedy
1     Adventure
2        Action
3     Adventure
4        Comedy
5        Action
6        Comedy
7        Horror
8        Comedy
9        Comedy
10        Drama
11        Drama
12       Horror
13        Drama
14       Comedy
15       Action
16      Romance
17      Comedy 
18        Drama
19     Adveture
Name: Genre, dtype: category
Categories (8, object): ['Action', 'Adventure', 'Adveture', 'Comedy', 'Comedy ', 'Drama', 'Horror',
                         'Romance']

movies.Year=movies.Year.astype('category')
  
movies.Year
  
0     2009
1     2008
2     2009
3     2010
4     2009
5     2009
6     2009
7     2008
8     2007
9     2011
10    2011
11    2007
12    2011
13    2010
14    2009
15    2011
16    2011
17    2007
18    2009
19    2011
Name: Year, dtype: category
Categories (5, int64): [2007, 2008, 2009, 2010, 2011]
movies.info()
  
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 20 entries, 0 to 19
Data columns (total 6 columns):
 #   Column          Non-Null Count  Dtype   
---  ------          --------------  -----   
 0   Film            20 non-null     category
 1   Genre           20 non-null     category
 2   CriticRating    20 non-null     int64   
 3   AudienceRating  20 non-null     int64   
 4   BudgetMillions  20 non-null     int64   
 5   Year            20 non-null     category
dtypes: category(3), int64(3)
memory usage: 1.9 KB
movies.describe()
  
       CriticRating  AudienceRating  BudgetMillions
count     20.000000       20.000000       20.000000
mean      52.450000       63.950000       43.900000
std       30.112902       16.506697       57.486749
min        4.000000       40.000000        7.000000
25%       36.750000       50.250000       16.000000
50%       52.500000       63.500000       24.000000
75%       81.000000       74.250000       35.000000
max       93.000000       93.000000      200.000000
import matplotlib.pyplot as plt
import seaborn as sns
%matplotlib.inline

import warnings
warnings.filterwarnings('ignore')
j=sns.jointplot(data=movies, x='CriticRating', y='AudienceRating')
plt.show()
j=sns.jointplot(data=movies, x='CriticRating', y='AudienceRating', kind='reg')
plt.show()
>>> j=sns.jointplot(data=movies, x='CriticRating', y='AudienceRating', kind='hex')
>>> plt.show()
>>> m1=sns.distplot(movies.CriticRating)
>>> plt.show()
>>> m2=sns.distplot(movies.AudienceRating, bins=2)
>>> plt.show()
>>> m2=sns.distplot(movies.AudienceRating, bins=5)
>>> plt.show()
>>> sns.set_style('darkgrid')
>>> plt.show()
>>> m2=sns.distplot(movies.AudienceRating, bins=5)
...                 
>>> plt.show()
...                 
>>> sns.set_style('white')
...                 
>>> plt.show()
...                 
>>> m2=sns.distplot(movies.AudienceRating, bins=5)
...                 
>>> plt.show()
...                 
>>> plt.hist(movies.BudgetMillions)
...                 
(array([10.,  7.,  0.,  0.,  0.,  1.,  0.,  0.,  0.,  2.]), array([  7. ,  26.3,  45.6,  64.9,  84.2, 103.5, 122.8, 142.1, 161.4,
       180.7, 200. ]), <BarContainer object of 10 artists>)
>>> plt.show()
...                 
>>> vis1=sns.lmplot(data=movies, x='CriticRating', y='AudienceRating', fit_reg=False, hue='Genre')
...                 
>>> plt.show()           

>>> vis1=sns.lmplot(data=movies, x='CriticRating', y='AudienceRating', fit_reg=True, hue='Genre', size=5)
>>> plt.show()
