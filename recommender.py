import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

resources = pd.read_csv('resources.csv')

cv = CountVectorizer()

vector = cv.fit_transform(resources['topic']).toarray()

similarity = cosine_similarity(vector)
def recommend(topic):

    topic = topic.lower()

    indices = resources[
        resources['topic'].str.lower() == topic
    ].index

    if len(indices) == 0:
        return []

    idx = indices[0]

    distances = similarity[idx]

    resource_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommendations = []

    for i in resource_list:
       recommendations.append({
      "Title": resources.iloc[i[0]].title,
      "Topic": resources.iloc[i[0]].topic,
      "Type": resources.iloc[i[0]].type,
      "Rating": resources.iloc[i[0]].rating
})

    return recommendations