import pandas as pd
from flask import Flask, render_template, request, jsonify, g
from models.reSys import ReSys

app = Flask(__name__, template_folder='./')

df = pd.DataFrame()
task_complete = False

@app.route("/", methods=['GET', 'POST'])
def index():
    return render_template("main.html")

@app.route("/start_searching", methods=['POST'])
def start_searching_route():
    global df, task_complete
    data = request.json
    investment_preference = data.get('investment_preference')
    capital = data.get('capital')
    category = data.get('category')
    search_term = data.get('search_term')

    system = ReSys(investment_preference=investment_preference, capital=capital, category=category, search_term=search_term)
    df = system.eval()
    task_complete = True
    return jsonify({"status": "success"})


@app.route("/check_status", methods=['GET'])
def check_status():
    global task_complete
    if task_complete:
        return jsonify({"status": "complete"})
    else:
        return jsonify({"status": "pending"})


@app.route("/loading", methods=['GET'])
def loading():
    investment_preference = request.args.get("investment_preference")
    capital = request.args.get("capital")
    category = request.args.get("category")
    search_term = request.args.get("search_term")
    
    return render_template("./loading/loading.html", 
                            investment_preference=investment_preference, 
                            capital=capital, 
                            category=category, 
                            search_term=search_term)


@app.route("/loading_complete", methods=['GET'])
def loading_complete():
    global df
    page = request.args.get('page', 1, type=int)  # 기본적으로 1페이지
    per_page = 10  # 한 페이지에 10개의 뉴스 기사
    start = (page - 1) * per_page
    end = start + per_page
    total_pages = (len(df) // per_page) + 1 if len(df) % per_page != 0 else len(df) // per_page

    # 해당 페이지에 맞는 데이터만 슬라이싱해서 전달
    page_data = df[start:end]
    return render_template("./search/main.html", news=page_data.to_dict(orient='records'), page=page, total_pages=total_pages)


if __name__ == "__main__":
    app.run(debug=True)
