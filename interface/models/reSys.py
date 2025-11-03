import numpy as np
import pandas as pd
import re
import threading
import ast
import time
from gensim.models import FastText
from sklearn.metrics.pairwise import cosine_similarity


class ReSys():
  def __init__(self,investment_preference, capital, search_term, category):
    self.start = time.time()
    print("start:",self.start)
    self.model = FastText.load("../data/test_model")  # 모델 로드
    self.dict = pd.read_csv("../data/re_dict.csv")  # 유사 단어 사전 로드
    self.asset_dict= pd.read_csv("../data/asset_keword_dict.csv")
    # 기존 코드
    ### self.df = pd.read_csv('../data/tokenized_data.csv')
    # 메모리 사용을 줄이기 위한 chunksize 지정 10만개
    chunks = pd.read_csv('../data/tokenized_data.csv', chunksize=100000)
    filtered_chunks = []
    for chunk in chunks:
      filtered = chunk[chunk['category'] == category]
      filtered_chunks.append(filtered)
    self.df = pd.concat(filtered_chunks)
    if "Unnamed: 0" in self.df.columns:
      self.df.drop("Unnamed: 0", axis=1, inplace=True)
    self.investment_preference=investment_preference
    self.capital=capital
    self.search_term=search_term
    self.category=category
    print("End of __init__, df length", len(self.df), time.time()-self.start)

  def process_data(self,data):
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

  def make_cosine_similarity(self, user_input_vector):
    # 데이터 무결성을 개선하여 로딩시간 개선
    mean_vectors = np.vstack(self.df['mean_vector'].apply(self.process_data).values)
    similarities = cosine_similarity([user_input_vector], mean_vectors)
    return similarities[0]

  def check_similarity(self, investment_preference, capital, search_term, category):
    # 키워드 만들기
    keywords = self.to_keywords(investment_preference, capital, search_term, category)
    self.df = self.df.dropna(subset=['mean_vector'])  # NaN 제거
    user_input_vector = self.mean_vector(keywords)  # 사용자 입력의 벡터 계산

    similarities = self.make_cosine_similarity(user_input_vector)
    self.df['Similarity'] = similarities
    return self.list_up_news(self.df)

  # 예측 시작
  def eval(self):
    return self.check_similarity(self.investment_preference, self.capital, self.search_term, self.category)  # 체크 후 결과 반환