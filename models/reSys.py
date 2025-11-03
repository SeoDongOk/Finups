import numpy as np
import pandas as pd
import re
from gensim.models import FastText
from sklearn.metrics.pairwise import cosine_similarity
import ast
import time

class ReSys():
  
  def __init__(self):
    model = FastText(vector_size=100, window=5, sg=1, min_count=2)
    self.model = FastText.load("../data/test_model")  # 모델 로드
    self.dict = pd.read_csv("../data/re_dict.csv")  # 유사 단어 사전 로드
    self.asset_dict= pd.read_csv("../data/asset_keword_dict.csv")
    self.df = pd.read_csv('../data/tokenized_data.csv')
    if "Unnamed: 0" in self.df.columns:
      self.df.drop("Unnamed: 0", axis=1, inplace=True)
    print("End of __init__, df length", len(self.df))
    self.start = time.time()

  def process_data(self,data):
    import numpy as np
    try:
      data_cleaned = re.sub(r'\s+', ',', data.strip()[1:-1])
      if data_cleaned ==np.nan:
          return data_cleaned
      return [float(x) for x in data_cleaned.split(',') if x]
    except:
      print("data_cleaned:",len(data_cleaned))
      return np.nan


  def to_keywords(self, investment_preference, capital, search_term, category):
    self.df = self.df.loc[self.df['category'] == category ]  # 관심사에 따른 데이터 필터링
    sim_words = ast.literal_eval(self.dict["유사단어"][self.dict["투자성향"] == investment_preference].values[0])
    capital_dict = ast.literal_eval(self.asset_dict["유사단어"][self.asset_dict["자산규모"] == capital].values[0])
    keywords=[]
    keywords.append(search_term)
    keywords.extend(sim_words)
    keywords.extend(capital_dict)
    return keywords

  # 벡터 평균화
  def mean_vector(self, tokens):
    return np.mean([self.model.wv[token] for token in tokens if token in self.model.wv], axis=0)

  # 유사도 순으로 데이터 프레임 정렬
  def list_up_news(self, df):
    df_sorted = df.sort_values(by='Similarity', ascending=False)
    return df_sorted

  def check_similarity(self, investment_preference="안정형", capital="고액자산", search_term="인공지능", category="금융"):
    # 키워드 만들기
    keywords = self.to_keywords(investment_preference, capital, search_term,category) 
    self.df = self.df.dropna(subset=['mean_vector'])  # NaN 제거
    user_input_vector = self.mean_vector(keywords)  # 사용자 입력의 벡터 계
    self.df['mean_vector'] = self.df['mean_vector'].apply(self.process_data)
    similarities = cosine_similarity([user_input_vector], self.df['mean_vector'].tolist())
    self.df['Similarity'] = similarities[0]
    return self.list_up_news(self.df)  # 유사도 순으로 뉴스 정렬

  # 예측 시작
  def eval(self):
    return self.check_similarity()  # 체크 후 결과 반환
  
if __name__ == "__main__":
  starter = ReSys()
  result=starter.eval()
  print(result.head())
  