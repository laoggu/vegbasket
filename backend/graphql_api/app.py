# -*- coding: utf-8 -*-
"""
GraphQL Flask 应用 - Ariadne 版
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Flask, request, jsonify, Response
from ariadne import graphql_sync
# 直接导入你写好的 schema 对象
from graphql_api.schema import schema   # 导的是变量，不是模块   # 确保该文件里已实例化好 schema

app = Flask(__name__)

# ------------------ 路由 ------------------
@app.route("/graphql", methods=["GET"])
def graphql_explorer():
    """返回手写 GraphQL Playground"""
    explorer_html = '''
    <!DOCTYPE html>
    <html>
    <head>
      <meta charset="utf-8" />
      <title>GraphQL Playground</title>
      <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        html, body { height: 100%; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }
        .wrap { display: flex; flex-direction: column; height: 100%; }
        header { background: #007cba; color: #fff; padding: 10px 15px; font-size: 18px; }
        .panels { flex: 1; display: flex; }
        .panel { flex: 1; display: flex; flex-direction: column; border-right: 1px solid #ddd; }
        .panel:last-child { border-right: none; }
        h3 { padding: 8px 12px; background: #f5f5f5; font-size: 14px; }
        textarea { flex: 1; resize: none; border: none; padding: 12px; font-family: monospace; font-size: 14px; }
        pre { flex: 1; margin: 0; padding: 12px; background: #fafafa; overflow: auto; white-space: pre-wrap; word-break: break-all; }
        button { margin: 10px 12px; padding: 8px 16px; background: #007cba; color: #fff; border: none; border-radius: 4px; cursor: pointer; }
        button:hover { background: #005a87; }
      </style>
    </head>
    <body>
      <div class="wrap">
        <header>GraphQL Playground</header>
        <div class="panels">
          <div class="panel">
            <h3>查询</h3>
            <textarea id="query">{
  user(id: 1) {
    id
    username
    email
  }
  users(limit: 2) {
    id
    username
  }
}</textarea>
          </div>
          <div class="panel">
            <h3>结果</h3>
            <pre id="result">点击「执行查询」查看结果</pre>
          </div>
        </div>
        <button onclick="executeQuery()">执行查询</button>
      </div>

      <script>
        async function executeQuery() {
          const q = document.getElementById('query').value;
          const r = document.getElementById('result');
          r.textContent = '执行中...';
          try {
            const res = await fetch('/graphql', {
              method: 'POST',
              headers: { 'Content-Type': 'application/json' },
              body: JSON.stringify({ query: q })
            });
            const data = await res.json();
            r.textContent = JSON.stringify(data, null, 2);
          } catch (e) {
            r.textContent = '错误: ' + e.message;
          }
        }
        window.addEventListener('load', executeQuery);
      </script>
    </body>
    </html>
    '''
    return Response(explorer_html, content_type="text/html; charset=utf-8")

@app.route("/graphql", methods=["POST"])
def graphql_server():
    if not request.content_type.startswith("application/json"):
        return jsonify({"error": "Content-Type must be application/json"}), 400
    data = request.get_json()
    success, result = graphql_sync(schema, data, context_value={"request": request})
    response = jsonify(result)
    response.headers["Content-Type"] = "application/json; charset=utf-8"
    return response, (200 if success else 400)

@app.route("/")
def index():
    return Response("""<h1>GraphQL API</h1>
    <p>访问 <a href="/graphql">GraphQL Explorer</a></p>""",
                    content_type="text/html; charset=utf-8")

if __name__ == "__main__":
    print("GraphQL 服务器启动在 http://localhost:5000/graphql")
    app.run(host="0.0.0.0", port=5000, debug=True)